# Кватернионы

Кватернионы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Кватернион задаёт поворот и позволяет составлять повороты умножением. Порядок множителей определяет порядок преобразований. У cglm компоненты `versor` расположены как `(x, y, z, w)`; операции интерполяции используют собственные условия нормализации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_linmath.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L33083) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8587) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L32320) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21640)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z (поворот, тангаж, рыскание)

  **Форма вызова [`glm_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21640):**

  ```lm2
  math\linear\cglm\euler_xyz_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-488) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-479) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-488) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5cc68970f63f084b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21647)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z левой рукой (по тангажу, рысканью)

  **Форма вызова [`glm_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21647):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_lh.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_lh.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_520ad81c885f1789).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21654)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z правой рукой (по тангажу, рысканию)

  **Форма вызова [`glm_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21654):**

  ```lm2
  math\linear\cglm\euler_xyz_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_rh.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_rh.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_adcca001cadef739).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21661)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y (шаг поворота относительно рыскания)

  **Форма вызова [`glm_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21661):**

  ```lm2
  math\linear\cglm\euler_xzy_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-505) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-505) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f1ab7b668b0d176).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21668)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y левой рукой (шаг поворота по рысканью)

  **Форма вызова [`glm_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21668):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_lh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_lh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9b8668959b9b276).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21675)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке x z y правой рукой (шаг поворота по рысканью)

  **Форма вызова [`glm_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21675):**

  ```lm2
  math\linear\cglm\euler_xzy_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_rh.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_rh.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d36b4965920d0bf7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21682)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z (тангаж, крен, отклонение от курса)

  **Форма вызова [`glm_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21682):**

  ```lm2
  math\linear\cglm\euler_yxz_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-522) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-513) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-522) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4672d5e95e34096a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21689)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z левой рукой (тангаж, крен, отклонение от курса)

  **Форма вызова [`glm_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21689):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_lh.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06be3bccca7a5d6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21696)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z правой рукой (тангаж, крен, рыскание)

  **Форма вызова [`glm_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21696):**

  ```lm2
  math\linear\cglm\euler_yxz_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-85) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_rh.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_rh.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-85) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af7b9c1e496d6036).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21703)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x (по тангажу и рысканию)

  **Форма вызова [`glm_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21703):**

  ```lm2
  math\linear\cglm\euler_yzx_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-539) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-530) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-539) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e67f12b7ff3cfdd2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21710)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x левой рукой (по тангажу и рысканью)

  **Форма вызова [`glm_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21710):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_lh.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_lh.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38fefed19067fe81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21717)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x правой рукой (по тангажу и рысканью)

  **Форма вызова [`glm_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21717):**

  ```lm2
  math\linear\cglm\euler_yzx_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_739f0fb394a05eeb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21724)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y (шаг крена по рысканью)

  **Форма вызова [`glm_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21724):**

  ```lm2
  math\linear\cglm\euler_zxy_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-556) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-547) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-556) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18534006e19f34d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21731)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y левой рукой (шаг крена по рысканию)

  **Форма вызова [`glm_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21731):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_lh.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_lh.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b437f6a00f46ba9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21738)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y правой рукой (шаг крена по рысканию)

  **Форма вызова [`glm_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21738):**

  ```lm2
  math\linear\cglm\euler_zxy_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_rh.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_rh.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8047b544ff5cc286).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21745)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x (поворот по тангажу по рысканию)

  **Форма вызова [`glm_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21745):**

  ```lm2
  math\linear\cglm\euler_zyx_quat(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-564) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6787b8827efbbb79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21752)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x левой рукой (по тангажу по рысканию)

  **Форма вызова [`glm_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L21752):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_lh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_lh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_lh.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a1ee5aab9f8ca0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21759)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке z y x правой рукой (рыскание по тангажу)

  **Форма вызова [`glm_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L21759):**

  ```lm2
  math\linear\cglm\euler_zyx_quat_rh(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler_to_quat_rh.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler_to_quat_rh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58cfa58aca0f2e71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16112)

  преобразовать mat3 в кватернион

  **Форма вызова [`glm_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16112):**

  ```lm2
  math\linear\cglm\mat3_quat(input_m input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:16099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16099)

  Источник: [mat3.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:16099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16099) · [mat3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:16099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16099)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2891b2d1dcb18843).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18090)

  преобразовать часть вращения mat4 в кватернион

  **Форма вызова [`glm_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18090):**

  ```lm2
  math\linear\cglm\mat4_quat(input_m input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-450) · [Адаптер LMX: math.lm2:18077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18077)

  Источник: [mat4.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-442) · [Адаптер LMX: math.lm2:18077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18077) · [mat4.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-450) · [Адаптер LMX: math.lm2:18077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18077)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72d92d38732c369a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23466)

  преобразовать кватернион в mat3

  **Форма вызова [`glm_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23466):**

  ```lm2
  math\linear\cglm\quat_mat3(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-578) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447)

  Источник: [quat.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-570) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447) · [quat.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-578) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_601240f3797aa9c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23473)

  преобразовать кватернион в mat3 (транспонированный)

  **Форма вызова [`glm_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23473):**

  ```lm2
  math\linear\cglm\quat_mat3t(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-617) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447)

  Источник: [quat.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-609) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447) · [quat.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-617) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccaa736cfbe1b031).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23497)

  преобразовать кватернион в mat4

  **Форма вызова [`glm_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23497):**

  ```lm2
  math\linear\cglm\quat_mat4(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-484) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478)

  Источник: [quat.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-476) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478) · [quat.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-484) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_436a9d086d2afb2f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23504)

  преобразовать кватернион в mat4 (транспонированный)

  **Форма вызова [`glm_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23504):**

  ```lm2
  math\linear\cglm\quat_mat4t(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-531) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478)

  Источник: [quat.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-523) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478) · [quat.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-531) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c0c42f62f4ec091).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21765)

  **Форма вызова [`glmc_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L21765):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-67)

  Источник: [euler.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4b3c12c8c4aeb7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21771)

  **Форма вызова [`glmc_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L21771):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-73)

  Источник: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_77646948f55772d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21777)

  **Форма вызова [`glmc_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L21777):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-79)

  Источник: [euler.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b84d30bb795f9207).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21783)

  **Форма вызова [`glmc_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L21783):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-85)

  Источник: [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c58e0b8b60414ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21789)

  **Форма вызова [`glmc_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L21789):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-91)

  Источник: [euler.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e623a712fe63a2f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21795)

  **Форма вызова [`glmc_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L21795):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx_quat(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-97)

  Источник: [euler.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f14decc153f00689).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16105)

  **Форма вызова [`glmc_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L16105):**

  ```lm2
  math\linear\cglm\glmc_mat3_quat(input_m input_dest)
  ```

  **Реализация C:** [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-67)

  Источник: [mat3.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:16099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16099) · [mat3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f108a5817d1cad5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18083)

  **Форма вызова [`glmc_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L18083):**

  ```lm2
  math\linear\cglm\glmc_mat4_quat(input_m input_dest)
  ```

  **Реализация C:** [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-97)

  Источник: [mat4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:18077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18077) · [mat4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4039ebd3b06ff369).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23453)

  **Форма вызова [`glmc_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L23453):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3(input_q input_dest)
  ```

  **Реализация C:** [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-157)

  Источник: [quat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447) · [quat.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b6c164fef0dcd09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23459)

  **Форма вызова [`glmc_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L23459):**

  ```lm2
  math\linear\cglm\glmc_quat_mat3t(input_q input_dest)
  ```

  **Реализация C:** [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-163)

  Источник: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:23447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23447) · [quat.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b709f5e3f097bf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23484)

  **Форма вызова [`glmc_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L23484):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4(input_q input_dest)
  ```

  **Реализация C:** [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-145)

  Источник: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478) · [quat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a49a4cee849aafd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23490)

  **Форма вызова [`glmc_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L23490):**

  ```lm2
  math\linear\cglm\glmc_quat_mat4t(input_q input_dest)
  ```

  **Реализация C:** [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-151)

  Источник: [quat.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:23478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23478) · [quat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa48fe179174b278).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L26568)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z (поворот, тангаж, рыскание)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_xyz_quat`](../../docs/core_catalog/bindings/math.lm2#L26568):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat(input_angles)
  ```

  <a id="worked-capi_ca6d7ea73e0264c2"></a>
  **Пример на LMX · `glms_euler_xyz_quat`**

  Соберём входные данные для `glms_euler_xyz_quat` в одном описании метода.

  ```lm2
  ReadGlmsEulerXyzQuat:
      angles :math\linear\cglm\vec3s
      return: math\linear\cglm\versors
      run:
          return: math\linear\cglm\glms_euler_xyz_quat(angles)
  ```

  При вызове `run` получим значение типа `versors`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca6d7ea73e0264c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26574)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z левой рукой (по тангажу, рысканью)

  **Форма вызова [`glms_euler_xyz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26574):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_lh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_lh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60883d9cc5479a0a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26580)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x y z правой рукой (по тангажу, рысканию)

  **Форма вызова [`glms_euler_xyz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26580):**

  ```lm2
  math\linear\cglm\glms_euler_xyz_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_rh.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_rh.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ecb44a618ae34dc1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L26587)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y (шаг поворота относительно рыскания)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_xzy_quat`](../../docs/core_catalog/bindings/math.lm2#L26587):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-173) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8dc8dbc9f408a02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26593)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке x z y левой рукой (шаг поворота по рысканью)

  **Форма вызова [`glms_euler_xzy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26593):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_lh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_lh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7c398a63d10d1cc8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26599)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке x z y правой рукой (шаг поворота по рысканью)

  **Форма вызова [`glms_euler_xzy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26599):**

  ```lm2
  math\linear\cglm\glms_euler_xzy_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_rh.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_rh.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad7544c43f12e498).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L26606)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z (тангаж, крен, отклонение от курса)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_yxz_quat`](../../docs/core_catalog/bindings/math.lm2#L26606):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-188) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40e9b3b86c9700c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26612)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z левой рукой (тангаж, крен, отклонение от курса)

  **Форма вызова [`glms_euler_yxz_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26612):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_lh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_lh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93b005c80bbb85ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26618)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y x z правой рукой (тангаж, крен, рыскание)

  **Форма вызова [`glms_euler_yxz_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26618):**

  ```lm2
  math\linear\cglm\glms_euler_yxz_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_rh.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_rh.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3f7b5a3c6248f9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L26625)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x (по тангажу и рысканию)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_yzx_quat`](../../docs/core_catalog/bindings/math.lm2#L26625):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-203) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_424bc2d493483310).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26631)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x левой рукой (по тангажу и рысканью)

  **Форма вызова [`glms_euler_yzx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26631):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_lh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_lh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_afe7186f3bb8571c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26637)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке y z x правой рукой (по тангажу и рысканью)

  **Форма вызова [`glms_euler_yzx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26637):**

  ```lm2
  math\linear\cglm\glms_euler_yzx_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_rh.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_rh.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36514bef5cd85b85).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L26644)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y (шаг крена по рысканью)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_zxy_quat`](../../docs/core_catalog/bindings/math.lm2#L26644):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7d1402db1cdf4cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26650)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y левой рукой (шаг крена по рысканию)

  **Форма вызова [`glms_euler_zxy_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26650):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_lh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_lh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2dee99c035fbc914).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26656)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z x y правой рукой (шаг крена по рысканию)

  **Форма вызова [`glms_euler_zxy_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26656):**

  ```lm2
  math\linear\cglm\glms_euler_zxy_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_rh.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_rh.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1014db6f8e011952).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L26663)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x (поворот по тангажу по рысканию)

  **Результат:** кватернион

  **Форма вызова [`glms_euler_zyx_quat`](../../docs/core_catalog/bindings/math.lm2#L26663):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e764c9a2d837840b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26669)

  создает кватернион NEW, используя углы вращения, и выполняет вращения в порядке z y x левой рукой (по тангажу по рысканию)

  **Форма вызова [`glms_euler_zyx_quat_lh`](../../docs/core_catalog/bindings/math.lm2#L26669):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_lh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_lh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_lh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_lh.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78cc827869811a50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26675)

  создает кватернион NEW, используя углы поворота, и выполняет вращения в порядке z y x правой рукой (рыскание по тангажу)

  **Форма вызова [`glms_euler_zyx_quat_rh`](../../docs/core_catalog/bindings/math.lm2#L26675):**

  ```lm2
  math\linear\cglm\glms_euler_zyx_quat_rh(input_angles)
  ```

  **Реализация в заголовке:** [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  Источник: [euler_to_quat_rh.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561) · [euler_to_quat_rh.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fhanded%2Feuler_to_quat_rh.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:26561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b048dd313b436db9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12033)

  **Форма вызова [`glms_mat3_quat`](../../docs/core_catalog/bindings/math.lm2#L12033):**

  ```lm2
  math\linear\cglm\glms_mat3_quat(input_m)
  ```

  **Реализация в заголовке:** [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-191) · [Адаптер LMX: math.lm2:12028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12028)

  Источник: [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-191) · [Адаптер LMX: math.lm2:12028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12028) · [mat3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:12028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12028)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cec871dbe91a489).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L12603)

  **Форма вызова [`glms_mat4_quat`](../../docs/core_catalog/bindings/math.lm2#L12603):**

  ```lm2
  math\linear\cglm\glms_mat4_quat(input_m)
  ```

  **Реализация в заголовке:** [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12598)

  Источник: [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12598) · [mat4.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:12598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12598)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07246ab4ba66c73c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L28705)

  **Форма вызова [`glms_quat_mat3`](../../docs/core_catalog/bindings/math.lm2#L28705):**

  ```lm2
  math\linear\cglm\glms_quat_mat3(input_q)
  ```

  **Реализация в заголовке:** [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:28700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28700)

  Источник: [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:28700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28700) · [quat.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:28700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28700)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63c2794ec8edc8cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L28711)

  **Форма вызова [`glms_quat_mat3t`](../../docs/core_catalog/bindings/math.lm2#L28711):**

  ```lm2
  math\linear\cglm\glms_quat_mat3t(input_q)
  ```

  **Реализация в заголовке:** [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:28700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28700)

  Источник: [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:28700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28700) · [quat.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-381) · [Адаптер LMX: math.lm2:28700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28700)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_260c2f6f033f02c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L28720)

  **Форма вызова [`glms_quat_mat4`](../../docs/core_catalog/bindings/math.lm2#L28720):**

  ```lm2
  math\linear\cglm\glms_quat_mat4(input_q)
  ```

  **Реализация в заголовке:** [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28715)

  Источник: [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28715) · [quat.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-339) · [Адаптер LMX: math.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_967c49506bfe9f00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L28726)

  **Форма вызова [`glms_quat_mat4t`](../../docs/core_catalog/bindings/math.lm2#L28726):**

  ```lm2
  math\linear\cglm\glms_quat_mat4t(input_q)
  ```

  **Реализация в заголовке:** [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28715)

  Источник: [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28715) · [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-353) · [Адаптер LMX: math.lm2:28715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28715)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f44acaa118584523).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L33331)

  **Форма вызова [`mat4x4_from_quat`](../../docs/core_catalog/bindings/math.lm2#L33331):**

  ```lm2
  math\linear\linmath\mat4x4_from_quat(input_M input_q)
  ```

  **Реализация в заголовке:** [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:33325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33325)

  Источник: [linmath.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:33325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7548bf46b7a529f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:502 (linmath: mat4x4_from_quat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:33325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33325)

- [`math\linear\mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L33304)

  **Форма вызова [`mat4x4o_mul_quat`](../../docs/core_catalog/bindings/math.lm2#L33304):**

  ```lm2
  math\linear\linmath\mat4x4o_mul_quat(input_R input_M input_q)
  ```

  **Реализация в заголовке:** [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:33296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33296)

  Источник: [linmath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:33296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33296)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_eb29e7bbed411826).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:532 (linmath: mat4x4o_mul_quat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:33296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33296)

- [`math\linear\qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L32585)

  Единичный кватернион к матрице вращения

  **Форма вызова [`qf16_to_matrix`](../../docs/core_catalog/bindings/math.lm2#L32585):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_matrix(input_dest input_q)
  ```

  **Реализация C:** [fixquat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-124)

  Источник: [fixquat.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-123) · [fixquat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:32578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32578)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e895db2fac699dbc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:53 (libfixmatrix: qf16_to_matrix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:32578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32578)

- [`math\linear\quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L33380)

  **Форма вызова [`quat_from_mat4x4`](../../docs/core_catalog/bindings/math.lm2#L33380):**

  ```lm2
  math\linear\linmath\quat_from_mat4x4(input_q input_M)
  ```

  **Реализация в заголовке:** [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:33374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33374)

  Источник: [linmath.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:33374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_3ac1e07691cec9fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:546 (linmath: quat_from_mat4x4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:33374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33374)

<a id="family-arithmetic"></a>
### Арифметика

| Аргументы | Назначение и использование |
| --- | --- |
| `p`, `q`, `r` | Кватернионы cglm/linmath имеют порядок `[x, y, z, w]`; `qf16` хранит Q16.16 в полях `a, b, c, d`, где `a` — действительная часть. В linmath `quat_conj`/`quat_mul` аргумент `r` — результат, а в `quat_mul_vec3` — выходной vec3. |
| `dest` | Результат операции; у `glms_*` он возвращается значением. Нормализация без отдельного назначения меняет `q`. |
| `angle`, `axis`, `x`, `y`, `z` | Ось задаётся вектором либо тремя компонентами; угол поворота — в радианах. |
| `s`, `power`, `weight` | Множитель, показатель степени либо вес усреднения; в `qf16_*` эти значения также имеют формат Q16.16. |

- [`math\linear\quat`](../../docs/core_catalog/bindings/math.lm2#L23398)

  создает кватернион NEW с отдельными компонентами оси

  **Форма вызова [`glm_quat`](../../docs/core_catalog/bindings/math.lm2#L23398):**

  ```lm2
  math\linear\cglm\quat(input_q input_angle input_x input_y input_z)
  ```

  **Реализация в заголовке:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:23379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23379)

  Источник: [quat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:23379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23379) · [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:23379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1c4aa760e8e4f41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_add`](../../docs/core_catalog/bindings/math.lm2#L28464)

  добавить (покомпонентно) два кватерниона и сохранить результат в dest

  **Форма вызова [`glm_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28464):**

  ```lm2
  math\linear\cglm\quat_add(input_p input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-349) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436)

  Источник: [quat.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-340) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436) · [quat.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-349) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca160fc41977cfbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28531)

  сопряженный кватернион

  **Форма вызова [`glm_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28531):**

  ```lm2
  math\linear\cglm\quat_conjugate(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  Источник: [quat.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-313) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a5014f58a3d44c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28497)

  скалярное произведение двух кватернионов

  **Форма вызова [`glm_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28497):**

  ```lm2
  math\linear\cglm\quat_dot(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:28484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28484)

  Источник: [quat.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:28484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28484) · [quat.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:28484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28484)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0fb1c52a043878ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23559)

  возвращает мнимую часть кватерниона

  **Форма вызова [`glm_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23559):**

  ```lm2
  math\linear\cglm\quat_imag(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

  Источник: [quat.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-377) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527) · [quat.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-385) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e85f0f0528cfc895).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28588)

  возвращает длину мнимой части кватерниона

  **Форма вызова [`glm_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28588):**

  ```lm2
  math\linear\cglm\quat_imaglen(input_q)
  ```

  <a id="worked-capi_d746cf5d218f0b88"></a>
  **Пример на LMX · `glm_quat_imaglen`**

  Измерим отклонение результата `quat_imaglen` от опорного значения `reference`.

  ```lm2
  float: observed := math\linear\cglm\quat_imaglen(q), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-409) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  Источник: [quat.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-402) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-409) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d746cf5d218f0b88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23566)

  возвращает нормализованную мнимую часть кватерниона

  **Форма вызова [`glm_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23566):**

  ```lm2
  math\linear\cglm\quat_imagn(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-398) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

  Источник: [quat.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-391) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527) · [quat.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-398) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d98c24d7919ef645).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:1167 (cglm: glm_quat_imagn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1167) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

- [`math\linear\quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28545)

  обратный ненулевому кватерниону

  **Форма вызова [`glm_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28545):**

  ```lm2
  math\linear\cglm\quat_inv(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  Источник: [quat.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-326) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36b1028e2bc2d4d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28472)

  умножает два кватерниона и сохраняет результат в dest, это также называется произведением Гамильтона

  **Форма вызова [`glm_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28472):**

  ```lm2
  math\linear\cglm\quat_mul(input_p input_q input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Согласно Википедии:
  Произведение двух кватернионов вращения [необходимы пояснения] будет эквивалентно вращению q, за которым следует вращение p.

  </details>

  **Реализация в заголовке:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-455) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436)

  Источник: [quat.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-441) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436) · [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-455) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f32378c5153e06ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28594)

  возвращает норму (величину) кватерниона

  **Форма вызова [`glm_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28594):**

  ```lm2
  math\linear\cglm\quat_norm(input_q)
  ```

  **Реализация в заголовке:** [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  Источник: [quat.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f429ccdb72066dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28625)

  Макросы: GLM_QUAT_IDENTITY_INIT GLM_QUAT_IDENTITY

  **Форма вызова [`glm_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28625):**

  ```lm2
  math\linear\cglm\quat_normalize(input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function:
  CGLM_INLINE void glm_quat_identity(версор q); CGLM_INLINE void glm_quat_init(версор q, float x, float y, float z, float w); CGLM_INLINE void glm_quat(версор q, float угол, float x, float y, float z); CGLM_INLINE void glm_quatv(версор q, угол float, ось vec3); CGLM_INLINE void glm_quat_copy(версор q, версия назначения); CGLM_INLINE void glm_quat_from_vecs(vec3 a, vec3 b, версия dest); CGLM_INLINE float glm_quat_norm(версор q); CGLM_INLINE void glm_quat_normalize(версор q); CGLM_INLINE void glm_quat_normalize_to(версия q, версия назначения); CGLM_INLINE float glm_quat_dot(версия p, версия q); CGLM_INLINE void glm_quat_conjugate(версор q, версия назначения); CGLM_INLINE void glm_quat_inv(версия q, версия назначения); CGLM_INLINE void glm_quat_add(версия p, версия q, версия dest); CGLM_INLINE void glm_quat_sub(версор p, версия q, версия dest); CGLM_INLINE float glm_quat_real(версор q); CGLM_INLINE void glm_quat_imag(версор q, vec3 dest); CGLM_INLINE void glm_quat_imagn(версор q, vec3 dest); CGLM_INLINE float glm_quat_imaglen(версор q); CGLM_INLINE float glm_quat_angle(версор q); CGLM_INLINE void glm_quat_axis(версор q, vec3 dest); CGLM_INLINE void glm_quat_mul(версор p, версия q, версия dest); CGLM_INLINE void glm_quat_mat4(versor q, mat4 dest); CGLM_INLINE void glm_quat_mat4t(версор q, mat4 dest); CGLM_INLINE void glm_quat_mat3(версор q, mat3 dest); CGLM_INLINE void glm_quat_mat3t(versor q, mat3 dest); CGLM_INLINE void glm_quat_lerp(версия from, версия для, float t, версия назначения); CGLM_INLINE void glm_quat_lerpc(версия от, версия до, float t, версия назначения); CGLM_INLINE void glm_quat_slerp(версия q, версия r, float t, версия назначения); CGLM_INLINE void glm_quat_slerp_longest(версия q, версия r, float t, версия назначения); CGLM_INLINE void glm_quat_nlerp(версия q, версия r, float t, версия назначения); CGLM_INLINE void glm_quat_look(vec3 глаз, версия оригинала, mat4 dest); CGLM_INLINE void glm_quat_for(vec3 dir, vec3 вперед, vec3 вверх, версия назначения); CGLM_INLINE void glm_quat_forp(vec3 from, vec3 to, vec3 вперед, vec3 вверх, версия назначения); CGLM_INLINE void glm_quat_rotatev(версор q, vec3 v, vec3 dest); CGLM_INLINE void glm_quat_rotate(mat4 m, версия q, mat4 dest); CGLM_INLINE void glm_quat_make(float * restrict src, версия адреса);

  </details>

  **Реализация в заголовке:** [quat.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604)

  Источник: [quat.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-8) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604) · [quat.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bcd857a0f165e19).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28552)

  нормализовать кватернион и сохранить результат в dest

  **Форма вызова [`glm_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28552):**

  ```lm2
  math\linear\cglm\quat_normalize_to(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  Источник: [quat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e398760657ccb109).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_real`](../../docs/core_catalog/bindings/math.lm2#L28600)

  возвращает действительную часть кватерниона

  **Форма вызова [`glm_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28600):**

  ```lm2
  math\linear\cglm\quat_real(input_q)
  ```

  **Реализация в заголовке:** [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-373) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  Источник: [quat.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-366) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-373) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79dc5992ac0e3ac6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28480)

  вычесть (покомпонентно) два кватерниона и сохранить результат в dest

  **Форма вызова [`glm_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28480):**

  ```lm2
  math\linear\cglm\quat_sub(input_p input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436)

  Источник: [quat.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-353) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436) · [quat.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0ab32a4e8c54fe8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quatv`](../../docs/core_catalog/bindings/math.lm2#L23442)

  создает кватернион NEW с вектором оси

  **Форма вызова [`glm_quatv`](../../docs/core_catalog/bindings/math.lm2#L23442):**

  ```lm2
  math\linear\cglm\quatv(input_q input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:23426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23426)

  Источник: [quat.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:23426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23426) · [quat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:23426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ca60dc0dc2b0f5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\versor_print`](../../docs/core_catalog/bindings/math.lm2#L23374)

  **Форма вызова [`glm_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23374):**

  ```lm2
  math\linear\cglm\versor_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:23362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23362)

  Источник: [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:23362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23362) · [io.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:23362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ffdc56f44d3a94cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L23388)

  **Форма вызова [`glmc_quat`](../../docs/core_catalog/bindings/math.lm2#L23388):**

  ```lm2
  math\linear\cglm\glmc_quat(input_q input_angle input_x input_y input_z)
  ```

  **Реализация C:** [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-31)

  Источник: [quat.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:23379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23379) · [quat.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9e74b49789275f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28442)

  **Форма вызова [`glmc_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28442):**

  ```lm2
  math\linear\cglm\glmc_quat_add(input_p input_q input_dest)
  ```

  **Реализация C:** [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-91)

  Источник: [quat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436) · [quat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7eee6d3d1dda7bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28506)

  **Форма вызова [`glmc_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28506):**

  ```lm2
  math\linear\cglm\glmc_quat_conjugate(input_q input_dest)
  ```

  **Реализация C:** [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-79)

  Источник: [quat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_507ae540379321c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28490)

  **Форма вызова [`glmc_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28490):**

  ```lm2
  math\linear\cglm\glmc_quat_dot(input_p input_q)
  ```

  **Реализация C:** [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-73)

  Источник: [quat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:28484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28484) · [quat.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7fe5de6ea41a5b08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23539)

  **Форма вызова [`glmc_quat_imag`](../../docs/core_catalog/bindings/math.lm2#L23539):**

  ```lm2
  math\linear\cglm\glmc_quat_imag(input_q input_dest)
  ```

  **Реализация C:** [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-109)

  Источник: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527) · [quat.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e94cb97383bed6ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28566)

  **Форма вызова [`glmc_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28566):**

  ```lm2
  math\linear\cglm\glmc_quat_imaglen(input_q)
  ```

  **Реализация C:** [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-121)

  Источник: [quat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a00d89b2b68648c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23545)

  **Форма вызова [`glmc_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L23545):**

  ```lm2
  math\linear\cglm\glmc_quat_imagn(input_q input_dest)
  ```

  **Реализация C:** [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-115)

  Источник: [quat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527) · [quat.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_984bbebe6f0d0d58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:1167 (cglm: glmc_quat_imagn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1167) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

- [`math\linear\glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28518)

  **Форма вызова [`glmc_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28518):**

  ```lm2
  math\linear\cglm\glmc_quat_inv(input_q input_dest)
  ```

  **Реализация C:** [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-85)

  Источник: [quat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8035cb5e165a2256).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28449)

  **Форма вызова [`glmc_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28449):**

  ```lm2
  math\linear\cglm\glmc_quat_mul(input_p input_q input_dest)
  ```

  **Реализация C:** [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-139)

  Источник: [quat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436) · [quat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_664ade40271e54e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28571)

  **Форма вызова [`glmc_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28571):**

  ```lm2
  math\linear\cglm\glmc_quat_norm(input_q)
  ```

  **Реализация C:** [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-55)

  Источник: [quat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21000115198cfa6c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28613)

  **Форма вызова [`glmc_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28613):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize(input_q)
  ```

  **Реализация C:** [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-67)

  Источник: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604) · [quat.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_883204ad1ece2bf2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28524)

  **Форма вызова [`glmc_quat_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28524):**

  ```lm2
  math\linear\cglm\glmc_quat_normalize_to(input_q input_dest)
  ```

  **Реализация C:** [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-61)

  Источник: [quat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52342a2088f32a64).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28576)

  **Форма вызова [`glmc_quat_real`](../../docs/core_catalog/bindings/math.lm2#L28576):**

  ```lm2
  math\linear\cglm\glmc_quat_real(input_q)
  ```

  **Реализация C:** [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-103)

  Источник: [quat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e14bd5a5df286067).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28456)

  **Форма вызова [`glmc_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28456):**

  ```lm2
  math\linear\cglm\glmc_quat_sub(input_p input_q input_dest)
  ```

  **Реализация C:** [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-97)

  Источник: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:28436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28436) · [quat.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ede08e9a1d08d797).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L23434)

  **Форма вызова [`glmc_quatv`](../../docs/core_catalog/bindings/math.lm2#L23434):**

  ```lm2
  math\linear\cglm\glmc_quatv(input_q input_angle input_axis)
  ```

  **Реализация C:** [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-37)

  Источник: [quat.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:23426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23426) · [quat.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2364eb0bea04e09d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23368)

  **Форма вызова [`glmc_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23368):**

  ```lm2
  math\linear\cglm\glmc_versor_print(input_vec input_ostream)
  ```

  **Реализация C:** [io.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-43)

  Источник: [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:23362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23362) · [io.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:23362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_edfc0418b0fe7670).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8856)

  создает кватернион NEW с отдельными компонентами оси

  **Результат:** кватернион

  **Форма вызова [`glms_quat`](../../docs/core_catalog/bindings/math.lm2#L8856):**

  ```lm2
  math\linear\cglm\glms_quat(input_angle input_x input_y input_z)
  ```

  **Реализация в заголовке:** [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8846)

  Источник: [quat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8846) · [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:8846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8846)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8bbde799de9ef3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L9813)

  придает значение идентичности

  **Результат:** тождественный кватернион

  **Форма вызова [`glms_quat_`](../../docs/core_catalog/bindings/math.lm2#L9813):**

  ```lm2
  math\linear\cglm\glms_quat_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (33)</summary>

  - [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-274) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-330) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-403) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-455) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-472) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-519) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-534) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-549) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)
  - [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)

  </details>

  Источник: [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805) · [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:9805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9805)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1bb7fe7d6f690ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28636)

  **Форма вызова [`glms_quat_add`](../../docs/core_catalog/bindings/math.lm2#L28636):**

  ```lm2
  math\linear\cglm\glms_quat_add(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630)

  Источник: [quat.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630) · [quat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-240) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef6d5a191f0760d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28667)

  **Форма вызова [`glms_quat_conjugate`](../../docs/core_catalog/bindings/math.lm2#L28667):**

  ```lm2
  math\linear\cglm\glms_quat_conjugate(input_q)
  ```

  **Реализация в заголовке:** [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662)

  Источник: [quat.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662) · [quat.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_886848ba0dcd36bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28658)

  **Форма вызова [`glms_quat_dot`](../../docs/core_catalog/bindings/math.lm2#L28658):**

  ```lm2
  math\linear\cglm\glms_quat_dot(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:28652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28652)

  Источник: [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:28652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28652) · [quat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:28652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28652)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2194da480cfece9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28691)

  **Форма вызова [`glms_quat_imaglen`](../../docs/core_catalog/bindings/math.lm2#L28691):**

  ```lm2
  math\linear\cglm\glms_quat_imaglen(input_q)
  ```

  **Реализация в заголовке:** [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681)

  Источник: [quat.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681) · [quat.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_321055e187cd32af).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L28740)

  **Форма вызова [`glms_quat_imagn`](../../docs/core_catalog/bindings/math.lm2#L28740):**

  ```lm2
  math\linear\cglm\glms_quat_imagn(input_q)
  ```

  **Реализация в заголовке:** [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-274) · [Адаптер LMX: math.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28730)

  Источник: [quat.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-274) · [Адаптер LMX: math.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28730) · [quat.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28730)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8ed1c3180df3a7e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28672)

  **Форма вызова [`glms_quat_inv`](../../docs/core_catalog/bindings/math.lm2#L28672):**

  ```lm2
  math\linear\cglm\glms_quat_inv(input_q)
  ```

  **Реализация в заголовке:** [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662)

  Источник: [quat.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662) · [quat.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1da69383a1faec1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28642)

  **Форма вызова [`glms_quat_mul`](../../docs/core_catalog/bindings/math.lm2#L28642):**

  ```lm2
  math\linear\cglm\glms_quat_mul(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-330) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630)

  Источник: [quat.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-330) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630) · [quat.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1dfb4bea85271b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28696)

  **Форма вызова [`glms_quat_norm`](../../docs/core_catalog/bindings/math.lm2#L28696):**

  ```lm2
  math\linear\cglm\glms_quat_norm(input_q)
  ```

  **Реализация в заголовке:** [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681)

  Источник: [quat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681) · [quat.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a9d8bddc013282b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28677)

  **Форма вызова [`glms_quat_normalize`](../../docs/core_catalog/bindings/math.lm2#L28677):**

  ```lm2
  math\linear\cglm\glms_quat_normalize(input_q)
  ```

  **Реализация в заголовке:** [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662)

  Источник: [quat.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662) · [quat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:28662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28662)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_62d00984a0a2f64f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28648)

  **Форма вызова [`glms_quat_sub`](../../docs/core_catalog/bindings/math.lm2#L28648):**

  ```lm2
  math\linear\cglm\glms_quat_sub(input_p input_q)
  ```

  **Реализация в заголовке:** [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630)

  Источник: [quat.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630) · [quat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:28630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15cf092a9349e356).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14033)

  создает кватернион NEW с вектором оси

  **Результат:** кватернион

  **Форма вызова [`glms_quatv`](../../docs/core_catalog/bindings/math.lm2#L14033):**

  ```lm2
  math\linear\cglm\glms_quatv(input_angle input_axis)
  ```

  **Реализация в заголовке:** [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-133) · [Адаптер LMX: math.lm2:14024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14024)

  Источник: [quat.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:14024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14024) · [quat.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-133) · [Адаптер LMX: math.lm2:14024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14024)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b47cf99c93a03516).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23698)

  **Форма вызова [`glms_versor_print`](../../docs/core_catalog/bindings/math.lm2#L23698):**

  ```lm2
  math\linear\cglm\glms_versor_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:23692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23692)

  Источник: [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:23692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23692) · [io.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:23692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c8091135693e8b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\qf16_add`](../../docs/core_catalog/bindings/math.lm2#L32669)

  Добавьте два кватерниона, dest = q + r

  **Форма вызова [`qf16_add`](../../docs/core_catalog/bindings/math.lm2#L32669):**

  ```lm2
  math\linear\libfixmatrix\qf16_add(input_dest input_q input_r)
  ```

  **Реализация C:** [fixquat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-25)

  Источник: [fixquat.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:32659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32659) · [fixquat.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:32659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32659)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_7e5420bcffd72436).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:24 (libfixmatrix: qf16_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:32659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32659)

- [`math\linear\qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L32695)

  Средневзвешенное значение двух кватернионов. Думайте об этом как q = w * q1 + (1 - w) * q2, но внутренний алгоритм учитывает отношения.

  **Форма вызова [`qf16_avg`](../../docs/core_catalog/bindings/math.lm2#L32695):**

  ```lm2
  math\linear\libfixmatrix\qf16_avg(input_dest input_q1 input_q2 input_weight)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Средневзвешенное значение См. http://www.acsu.buffalo.edu/~johnc/ave_sfm07.pdf.

  </details>

  **Реализация C:** [fixquat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-89)

  Источник: [fixquat.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-87) · [fixquat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:32684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32684)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2449dd299436a853).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:46 (libfixmatrix: qf16_avg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:32684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32684)

- [`math\linear\qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L32612)

  Сопряженное кватерниона

  **Форма вызова [`qf16_conj`](../../docs/core_catalog/bindings/math.lm2#L32612):**

  ```lm2
  math\linear\libfixmatrix\qf16_conj(input_dest input_q)
  ```

  **Реализация C:** [fixquat.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-5)

  Источник: [fixquat.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-4) · [fixquat.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32605)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_424ff4a7a943b459).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:18 (libfixmatrix: qf16_conj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32605)

- [`math\linear\qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32646)

  Разделить кватернион на скаляр

  **Форма вызова [`qf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32646):**

  ```lm2
  math\linear\libfixmatrix\qf16_div_s(input_dest input_q input_s)
  ```

  **Реализация C:** [fixquat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-43)

  Источник: [fixquat.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-42) · [fixquat.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:32637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32637)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0d7ed99fafeb573e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:30 (libfixmatrix: qf16_div_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:32637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32637)

- [`math\linear\qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L32894)

  Скалярное произведение двух кватернионов

  **Форма вызова [`qf16_dot`](../../docs/core_catalog/bindings/math.lm2#L32894):**

  ```lm2
  math\linear\libfixmatrix\qf16_dot(input_q input_r)
  ```

  **Реализация C:** [fixquat.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-51)

  Источник: [fixquat.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:32885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32885) · [fixquat.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:32885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32885)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b8b10c164bbc214e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:33 (libfixmatrix: qf16_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:32885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32885)

- [`math\linear\qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L32722)

  **Форма вызова [`qf16_from_v3d`](../../docs/core_catalog/bindings/math.lm2#L32722):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_v3d(input_q input_v input_a)
  ```

  **Реализация в заголовке:** [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:32714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32714)

  Источник: [fixquat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:32714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32714)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_caf67d397fb6d1ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:58 (libfixmatrix: qf16_from_v3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:32714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32714)

- [`math\linear\qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32679)

  Умножьте два кватерниона, dest = q * r.

  **Форма вызова [`qf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32679):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul(input_dest input_q input_r)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Умножьте два кватерниона, dest = a * b.

  </details>

  **Реализация C:** [fixquat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-14)

  Источник: [fixquat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-13) · [fixquat.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:32659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32659)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8ec9bb6f01782916).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:21 (libfixmatrix: qf16_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:32659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32659)

- [`math\linear\qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32654)

  Умножить кватернион на скаляр

  **Форма вызова [`qf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32654):**

  ```lm2
  math\linear\libfixmatrix\qf16_mul_s(input_dest input_q input_s)
  ```

  **Реализация C:** [fixquat.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-34)

  Источник: [fixquat.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-33) · [fixquat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:32637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32637)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_7c4add17fbb1e0a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:27 (libfixmatrix: qf16_mul_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:32637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32637)

- [`math\linear\qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L32881)

  Кватернионная норма

  **Форма вызова [`qf16_norm`](../../docs/core_catalog/bindings/math.lm2#L32881):**

  ```lm2
  math\linear\libfixmatrix\qf16_norm(input_q)
  ```

  **Реализация C:** [fixquat.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-57)

  Источник: [fixquat.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-56) · [fixquat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:32875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32875)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_5ca2106055515a97).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:36 (libfixmatrix: qf16_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:32875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32875)

- [`math\linear\qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L32619)

  Нормализовать кватернион

  **Форма вызова [`qf16_normalize`](../../docs/core_catalog/bindings/math.lm2#L32619):**

  ```lm2
  math\linear\libfixmatrix\qf16_normalize(input_dest input_q)
  ```

  **Реализация C:** [fixquat.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-63)

  Источник: [fixquat.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-62) · [fixquat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32605)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_ab3d6b934ae953d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:39 (libfixmatrix: qf16_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:32605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32605)

- [`math\linear\qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L32633)

  Степень кватерниона (возведение в степень)

  **Форма вызова [`qf16_pow`](../../docs/core_catalog/bindings/math.lm2#L32633):**

  ```lm2
  math\linear\libfixmatrix\qf16_pow(input_dest input_q input_power)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Кватернионная мощность

  </details>

  **Реализация C:** [fixquat.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-69)

  Источник: [fixquat.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-68) · [fixquat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:32624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32624)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_f7e0c40787bdfe37).

  **По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:42 (libfixmatrix: qf16_pow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:32624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32624)

- [`math\linear\qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L32797)

  **Форма вызова [`qf16_to_v3d`](../../docs/core_catalog/bindings/math.lm2#L32797):**

  ```lm2
  math\linear\libfixmatrix\qf16_to_v3d(input_v input_q)
  ```

  **Реализация в заголовке:** [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:32791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32791)

  Источник: [fixquat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:32791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32791)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0080df7c5e529414).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:66 (libfixmatrix: qf16_to_v3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:32791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32791)

- [`math\linear\quat_conj`](../../docs/core_catalog/bindings/math.lm2#L33391)

  **Форма вызова [`quat_conj`](../../docs/core_catalog/bindings/math.lm2#L33391):**

  ```lm2
  math\linear\linmath\quat_conj(input_r input_q)
  ```

  **Реализация в заголовке:** [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [Адаптер LMX: math.lm2:33385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33385)

  Источник: [linmath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [Адаптер LMX: math.lm2:33385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33385)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_0c6ed2899402f2dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:467 (linmath: quat_conj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-467) · [Адаптер LMX: math.lm2:33385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33385)

- [`math\linear\linmath\quat_mul`](../../docs/core_catalog/bindings/math.lm2#L33403)

  **Форма вызова [`quat_mul`](../../docs/core_catalog/bindings/math.lm2#L33403):**

  ```lm2
  math\linear\linmath\quat_mul(input_r input_p input_q)
  ```

  **Реализация в заголовке:** [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:33396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33396)

  Источник: [linmath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:33396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_820f9701500fc647).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:454 (linmath: quat_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:33396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33396)

- [`math\linear\quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L33483)

  **Форма вызова [`quat_mul_vec3`](../../docs/core_catalog/bindings/math.lm2#L33483):**

  ```lm2
  math\linear\linmath\quat_mul_vec3(input_r input_q input_v)
  ```

  **Реализация в заголовке:** [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:33475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33475)

  Источник: [linmath.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:33475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2dbf83450b655fa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:482 (linmath: quat_mul_vec3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-482) · [Адаптер LMX: math.lm2:33475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33475)

<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `q`, `ori` | Кватернион поворота `[x, y, z, w]`. |
| `v`, `a`, `b`, `from`, `to`, `dir`, `up`, `eye`, `pivot`, `axis` | Трёхкомпонентные векторы: вращаемый вектор, исходное/целевое направление, направление вверх, положение камеры, центр или ось поворота. |
| `m`, `model` | Матрица преобразования 4 × 4. Формы вращения без отдельного назначения меняют переданную матрицу. |
| `angle` | Угол поворота в радианах. |
| `dest`, `r` | Результирующий вектор, кватернион или матрица соответствующего типа. |

- [`math\linear\quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28582)

  возвращает угол кватерниона

  **Форма вызова [`glm_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28582):**

  ```lm2
  math\linear\cglm\quat_angle(input_q)
  ```

  <a id="worked-capi_10e69ae1930261cc"></a>
  **Пример на LMX · `glm_quat_angle`**

  Кватернион q задаёт поворот камеры на четверть оборота. Выразим угол в градусах.

  ```lm2
  float: radians := math\linear\cglm\quat_angle(q), degrees := radians * 57.29578
  ```

  Из 1,57 радиана получим примерно 90°.

  **Реализация в заголовке:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  Источник: [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-413) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10e69ae1930261cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23552)

  ось кватерниона

  **Форма вызова [`glm_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23552):**

  ```lm2
  math\linear\cglm\quat_axis(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

  Источник: [quat.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-429) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527) · [quat.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b1101405642b4ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_for`](../../docs/core_catalog/bindings/math.lm2#L21628)

  создает кватернион вращения взгляда

  **Форма вызова [`glm_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21628):**

  ```lm2
  math\linear\cglm\quat_for(input_dir input_up input_dest)
  ```

  **Реализация в заголовке:** [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-819) · [Адаптер LMX: math.lm2:21613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21613)

  Источник: [quat.h:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-810) · [Адаптер LMX: math.lm2:21613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21613) · [quat.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-819) · [Адаптер LMX: math.lm2:21613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21613)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_585c336c1b7c3470).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21556)

  создает кватернион вращения взгляда, используя позиции источника и назначения. Суффикс p обозначает позицию

  **Форма вызова [`glm_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21556):**

  ```lm2
  math\linear\cglm\quat_forp(input_from input_to input_up input_dest)
  ```

  **Реализация в заголовке:** [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-844) · [Адаптер LMX: math.lm2:21539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21539)

  Источник: [quat.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-833) · [Адаптер LMX: math.lm2:21539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21539) · [quat.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-844) · [Адаптер LMX: math.lm2:21539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21539)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_657527918721db07).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21609)

  вычислить вращающий вектор кватерниона A в вектор B

  **Форма вызова [`glm_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21609):**

  ```lm2
  math\linear\cglm\quat_from_vecs(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:21594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21594)

  Источник: [quat.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:21594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21594) · [quat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:21594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ec9f48341c9cbba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_look`](../../docs/core_catalog/bindings/math.lm2#L21816)

  создает матрицу вида, используя кватернион в качестве ориентации камеры

  **Форма вызова [`glm_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21816):**

  ```lm2
  math\linear\cglm\quat_look(input_eye input_ori input_dest)
  ```

  **Реализация в заголовке:** [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-801) · [Адаптер LMX: math.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21800)

  Источник: [quat.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-792) · [Адаптер LMX: math.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21800) · [quat.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-801) · [Адаптер LMX: math.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21800)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c53974077fff667).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18111)

  повернуть существующую матрицу преобразования, используя кватернион

  **Форма вызова [`glm_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18111):**

  ```lm2
  math\linear\cglm\quat_rotate(input_m input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-887) · [Адаптер LMX: math.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18095)

  Источник: [quat.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-878) · [Адаптер LMX: math.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18095) · [quat.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-887) · [Адаптер LMX: math.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18095)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd7705aee67b41d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18132)

  повернуть существующую матрицу преобразования, используя кватернион в точке поворота

  **Форма вызова [`glm_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18132):**

  ```lm2
  math\linear\cglm\quat_rotate_at(input_m input_q input_pivot)
  ```

  **Реализация в заголовке:** [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-902) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116)

  Источник: [quat.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-893) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116) · [quat.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-902) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_466734ad535f41f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18140)

  повернуть матрицу преобразования NEW, используя кватернион в точке поворота

  **Форма вызова [`glm_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18140):**

  ```lm2
  math\linear\cglm\quat_rotate_atm(input_m input_q input_pivot)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это создает матрицу вращения, предполагается, что у вас нет матрицы

  это должно работать быстрее, чем glm_quat_rotate_at, поскольку уменьшает один glm_translate.

  </details>

  **Реализация в заголовке:** [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-926) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116)

  Источник: [quat.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-912) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116) · [quat.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-926) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9662f95e768749).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23590)

  повернуть вектор, используя кватернион

  **Форма вызова [`glm_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23590):**

  ```lm2
  math\linear\cglm\quat_rotatev(input_q input_v input_dest)
  ```

  **Реализация в заголовке:** [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-859) · [Адаптер LMX: math.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23582)

  Источник: [quat.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-850) · [Адаптер LMX: math.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23582) · [quat.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-859) · [Адаптер LMX: math.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23582)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31cdce01698188c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28561)

  **Форма вызова [`glmc_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28561):**

  ```lm2
  math\linear\cglm\glmc_quat_angle(input_q)
  ```

  **Реализация C:** [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-127)

  Источник: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:28556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28556) · [quat.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c23ae2ce134b9cf0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23533)

  **Форма вызова [`glmc_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L23533):**

  ```lm2
  math\linear\cglm\glmc_quat_axis(input_q input_dest)
  ```

  **Реализация C:** [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-133)

  Источник: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:23527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23527) · [quat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_578cb843d346c7e1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21620)

  **Форма вызова [`glmc_quat_for`](../../docs/core_catalog/bindings/math.lm2#L21620):**

  ```lm2
  math\linear\cglm\glmc_quat_for(input_dir input_up input_dest)
  ```

  **Реализация C:** [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-205)

  Источник: [quat.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:21613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21613) · [quat.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_94f9f399fa7c423a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21547)

  **Форма вызова [`glmc_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L21547):**

  ```lm2
  math\linear\cglm\glmc_quat_forp(input_from input_to input_up input_dest)
  ```

  **Реализация C:** [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-211)

  Источник: [quat.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:21539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21539) · [quat.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1559d8899d2cbcc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21601)

  **Форма вызова [`glmc_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L21601):**

  ```lm2
  math\linear\cglm\glmc_quat_from_vecs(input_a input_b input_dest)
  ```

  **Реализация C:** [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-49)

  Источник: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:21594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21594) · [quat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_780828be1cb63c52).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21808)

  **Форма вызова [`glmc_quat_look`](../../docs/core_catalog/bindings/math.lm2#L21808):**

  ```lm2
  math\linear\cglm\glmc_quat_look(input_eye input_ori input_dest)
  ```

  **Реализация C:** [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-199)

  Источник: [quat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21800) · [quat.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aa65687e03d5422).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18103)

  **Форма вызова [`glmc_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L18103):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate(input_m input_q input_dest)
  ```

  **Реализация C:** [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-223)

  Источник: [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:18095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18095) · [quat.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8baba662a421076b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18152)

  **Форма вызова [`glmc_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18152):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_at(input_model input_q input_pivot)
  ```

  **Реализация C:** [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-229)

  Источник: [quat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:18144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18144) · [quat.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0907491eb2746e92).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18124)

  **Форма вызова [`glmc_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18124):**

  ```lm2
  math\linear\cglm\glmc_quat_rotate_atm(input_m input_q input_pivot)
  ```

  **Реализация C:** [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-235)

  Источник: [quat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18116) · [quat.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10d7f82c6a8b353a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23578)

  **Форма вызова [`glmc_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23578):**

  ```lm2
  math\linear\cglm\glmc_quat_rotatev(input_from input_to input_dest)
  ```

  **Реализация C:** [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-217)

  Источник: [quat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:23571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23571) · [quat.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dc8211c35554a622).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28686)

  **Форма вызова [`glms_quat_angle`](../../docs/core_catalog/bindings/math.lm2#L28686):**

  ```lm2
  math\linear\cglm\glms_quat_angle(input_q)
  ```

  **Реализация в заголовке:** [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681)

  Источник: [quat.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681) · [quat.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:28681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45f563228e041e6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L28735)

  **Форма вызова [`glms_quat_axis`](../../docs/core_catalog/bindings/math.lm2#L28735):**

  ```lm2
  math\linear\cglm\glms_quat_axis(input_q)
  ```

  **Реализация в заголовке:** [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28730)

  Источник: [quat.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28730) · [quat.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:28730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28730)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a3c25b1519c09f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L26687)

  **Форма вызова [`glms_quat_for`](../../docs/core_catalog/bindings/math.lm2#L26687):**

  ```lm2
  math\linear\cglm\glms_quat_for(input_dir input_up)
  ```

  **Реализация в заголовке:** [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26679)

  Источник: [quat.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-502) · [Адаптер LMX: math.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26679) · [quat.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e368fc9a602f940).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L26868)

  **Форма вызова [`glms_quat_forp`](../../docs/core_catalog/bindings/math.lm2#L26868):**

  ```lm2
  math\linear\cglm\glms_quat_forp(input_from input_to input_up)
  ```

  **Реализация в заголовке:** [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-519) · [Адаптер LMX: math.lm2:26858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26858)

  Источник: [quat.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-519) · [Адаптер LMX: math.lm2:26858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26858) · [quat.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:26858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_024d500f3fdf7e04).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L26511)

  **Форма вызова [`glms_quat_from_vecs`](../../docs/core_catalog/bindings/math.lm2#L26511):**

  ```lm2
  math\linear\cglm\glms_quat_from_vecs(input_a input_b)
  ```

  **Реализация в заголовке:** [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:26503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26503)

  Источник: [quat.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:26503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26503) · [quat.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:26503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26503)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_256cb9dc76601d00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22464)

  **Форма вызова [`glms_quat_look`](../../docs/core_catalog/bindings/math.lm2#L22464):**

  ```lm2
  math\linear\cglm\glms_quat_look(input_eye input_ori)
  ```

  **Реализация в заголовке:** [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:22456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22456)

  Источник: [quat.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-487) · [Адаптер LMX: math.lm2:22456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22456) · [quat.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-481) · [Адаптер LMX: math.lm2:22456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22456)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fded54886c77ad0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19048)

  **Форма вызова [`glms_quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L19048):**

  ```lm2
  math\linear\cglm\glms_quat_rotate(input_m input_q)
  ```

  **Реализация в заголовке:** [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-549) · [Адаптер LMX: math.lm2:19039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19039)

  Источник: [quat.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-549) · [Адаптер LMX: math.lm2:19039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19039) · [quat.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-543) · [Адаптер LMX: math.lm2:19039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19039)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f5b9d876a89cf2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19064)

  **Форма вызова [`glms_quat_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19064):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_at(input_m input_q input_pivot)
  ```

  **Реализация в заголовке:** [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19053)

  Источник: [quat.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19053) · [quat.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-557) · [Адаптер LMX: math.lm2:19053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19053)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c769f98810201a91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23723)

  **Форма вызова [`glms_quat_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23723):**

  ```lm2
  math\linear\cglm\glms_quat_rotate_atm(input_q input_pivot)
  ```

  **Реализация в заголовке:** [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [Адаптер LMX: math.lm2:23716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23716)

  Источник: [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [Адаптер LMX: math.lm2:23716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23716) · [quat.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-581) · [Адаптер LMX: math.lm2:23716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23716)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d42269d3fd81992).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23734)

  **Форма вызова [`glms_quat_rotatev`](../../docs/core_catalog/bindings/math.lm2#L23734):**

  ```lm2
  math\linear\cglm\glms_quat_rotatev(input_q input_v)
  ```

  **Реализация в заголовке:** [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-534) · [Адаптер LMX: math.lm2:23727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23727)

  Источник: [quat.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-534) · [Адаптер LMX: math.lm2:23727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23727) · [quat.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-528) · [Адаптер LMX: math.lm2:23727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23727)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_908c6d132529def6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L32710)

  Единичный кватернион от оси и угла. Ось должна иметь единичную длину и угол в радианах.

  **Форма вызова [`qf16_from_axis_angle`](../../docs/core_catalog/bindings/math.lm2#L32710):**

  ```lm2
  math\linear\libfixmatrix\qf16_from_axis_angle(input_dest input_axis input_angle)
  ```

  **Реализация C:** [fixquat.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-112)

  Источник: [fixquat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:32700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32700) · [fixquat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:32700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32700)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_46412928403c9f3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:50 (libfixmatrix: qf16_from_axis_angle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:32700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32700)

- [`math\linear\qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L32811)

  Поворот вектора с помощью кватерниона

  **Форма вызова [`qf16_rotate`](../../docs/core_catalog/bindings/math.lm2#L32811):**

  ```lm2
  math\linear\libfixmatrix\qf16_rotate(input_dest input_q input_v)
  ```

  **Реализация C:** [fixquat.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.c&lang=ru#line-142)

  Источник: [fixquat.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:32802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32802) · [fixquat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:32802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32802)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_adf80ad7aeb7cb19).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixquat.h:56 (libfixmatrix: qf16_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixquat.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:32802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32802)

- [`math\linear\linmath\quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L33369)

  **Форма вызова [`quat_rotate`](../../docs/core_catalog/bindings/math.lm2#L33369):**

  ```lm2
  math\linear\linmath\quat_rotate(input_r input_angle input_axis)
  ```

  **Реализация в заголовке:** [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:33361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33361)

  Источник: [linmath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:33361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6ddda6f6d81b91bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:474 (linmath: quat_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:33361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33361)

  <a id="scenario-linmath-quaternion-turn"></a>
  **Поворот направления на четверть оборота**

  Повернём направление (1,0,0) на 90° вокруг оси Z. Кватернион — четыре числа, которые совместно описывают пространственный поворот. Создадим его из единичной оси и угла π/2 радиан, затем применим к направлению.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathQuaternionTurn:
      return: int
      run:
          math\linear\linmath\vec3:
              axis := [0.0, 0.0, 1.0]
              direction := [1.0, 0.0, 0.0]
              turned := [0.0, 0.0, 0.0]
          rotation :math\linear\linmath\quat [0.0, 0.0, 0.0, 1.0]
          math\linear\linmath\quat_rotate(rotation 1.5707963267948966 axis)
          math\linear\quat_mul_vec3(turned rotation direction)
          Standard\assert(math\fabs(turned[0]) < 1e-6)
          Standard\assert(math\fabs(turned[1] - 1.0) < 1e-6)
          Standard\assert(math\fabs(turned[2]) < 1e-6)
          Standard\puts("turned direction = (0, 1, 0)")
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

- [`math\linear\quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28538)

  скопировать кватернион в другой

  **Форма вызова [`glm_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28538):**

  ```lm2
  math\linear\cglm\quat_copy(input_q input_dest)
  ```

  **Реализация в заголовке:** [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  Источник: [quat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5871231e110cde7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28619)

  придает значение идентичности

  **Форма вызова [`glm_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28619):**

  ```lm2
  math\linear\cglm\quat_identity(input_q)
  ```

  <a id="worked-capi_17358ef8cfa21d14"></a>
  **Пример на LMX · `glm_quat_identity`**

  Посчитаем вызовы `quat_identity` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math\linear\cglm\quat_identity(q)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604)

  Источник: [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604) · [quat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17358ef8cfa21d14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23522)

  создать кватернион идентификации каждого элемента данного array кватернионов

  **Форма вызова [`glm_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23522):**

  ```lm2
  math\linear\cglm\quat_identity_array(input_q input_count)
  ```

  **Реализация в заголовке:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:23509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23509)

  Источник: [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:23509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23509) · [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:23509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23509)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7fab8163e303aa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_init`](../../docs/core_catalog/bindings/math.lm2#L23421)

  инициализирует кватернион с необработанными значениями

  **Форма вызова [`glm_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23421):**

  ```lm2
  math\linear\cglm\quat_init(input_q input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:23402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23402)

  Источник: [quat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:23402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23402) · [quat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:23402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23402)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c30aded8ecd0e27a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_make`](../../docs/core_catalog/bindings/math.lm2#L13034)

  Создать кватернион из pointer

  **Форма вызова [`glm_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13034):**

  ```lm2
  math\linear\cglm\quat_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-944) · [Адаптер LMX: math.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13021)

  Источник: [quat.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-936) · [Адаптер LMX: math.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13021) · [quat.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-944) · [Адаптер LMX: math.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55a1cd74b3cf1c10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28512)

  **Форма вызова [`glmc_quat_copy`](../../docs/core_catalog/bindings/math.lm2#L28512):**

  ```lm2
  math\linear\cglm\glmc_quat_copy(input_q input_dest)
  ```

  **Реализация C:** [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-43)

  Источник: [quat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:28501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28501) · [quat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6f07ab51703caed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28608)

  **Форма вызова [`glmc_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L28608):**

  ```lm2
  math\linear\cglm\glmc_quat_identity(input_q)
  ```

  **Реализация C:** [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-13)

  Источник: [quat.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:28604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28604) · [quat.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40dfe408a41be291).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23515)

  **Форма вызова [`glmc_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23515):**

  ```lm2
  math\linear\cglm\glmc_quat_identity_array(input_q input_count)
  ```

  **Реализация C:** [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-19)

  Источник: [quat.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:23509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23509) · [quat.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4719f70e81633690).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23411)

  **Форма вызова [`glmc_quat_init`](../../docs/core_catalog/bindings/math.lm2#L23411):**

  ```lm2
  math\linear\cglm\glmc_quat_init(input_q input_x input_y input_z input_w)
  ```

  **Реализация C:** [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-25)

  Источник: [quat.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:23402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23402) · [quat.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2dc97e5497c0afca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13027)

  **Форма вызова [`glmc_quat_make`](../../docs/core_catalog/bindings/math.lm2#L13027):**

  ```lm2
  math\linear\cglm\glmc_quat_make(input_src input_dest)
  ```

  **Реализация C:** [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-241)

  Источник: [quat.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:13021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13021) · [quat.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dc85711a5405cb1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L23955)

  **Форма вызова [`glms_quat_identity`](../../docs/core_catalog/bindings/math.lm2#L23955):**

  ```lm2
  math\linear\cglm\glms_quat_identity()
  ```

  **Реализация в заголовке:** [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:23950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23950)

  Источник: [quat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:23950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23950)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_197ffcbf357d855a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23711)

  **Форма вызова [`glms_quat_identity_array`](../../docs/core_catalog/bindings/math.lm2#L23711):**

  ```lm2
  math\linear\cglm\glms_quat_identity_array(input_q input_count)
  ```

  **Реализация в заголовке:** [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23703)

  Источник: [quat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23703) · [quat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:23703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23703)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_401b4032e2dfb0ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L9789)

  **Форма вызова [`glms_quat_init`](../../docs/core_catalog/bindings/math.lm2#L9789):**

  ```lm2
  math\linear\cglm\glms_quat_init(input_x input_y input_z input_w)
  ```

  **Реализация в заголовке:** [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:9777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9777)

  Источник: [quat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:9777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9777) · [quat.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:9777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9777)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccee383e4a9bed80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L8788)

  **Форма вызова [`glms_quat_make`](../../docs/core_catalog/bindings/math.lm2#L8788):**

  ```lm2
  math\linear\cglm\glms_quat_make(input_src)
  ```

  **Реализация в заголовке:** [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8782)

  Источник: [quat.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-595) · [Адаптер LMX: math.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8782) · [quat.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-590) · [Адаптер LMX: math.lm2:8782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8782)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4e118fccd6a7ca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\linmath\quat_identity`](../../docs/core_catalog/bindings/math.lm2#L33695)

  **Форма вызова [`quat_identity`](../../docs/core_catalog/bindings/math.lm2#L33695):**

  ```lm2
  math\linear\linmath\quat_identity(input_q)
  ```

  **Реализация в заголовке:** [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [Адаптер LMX: math.lm2:33691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33691)

  Источник: [linmath.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [Адаптер LMX: math.lm2:33691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33691)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8bcc1fee37f014fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:449 (linmath: quat_identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-449) · [Адаптер LMX: math.lm2:33691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33691)

<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `q`, `r` | Два кватерниона, между которыми выполняется интерполяция. |
| `t` | Параметр интерполяции: 0 соответствует первому, 1 — второму кватерниону. |
| `dest` | Результат интерполяции; `glms_*` возвращает его значением. |

- [`math\linear\quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23621)

  интерполирует между двумя кватернионами, используя линейную интерполяцию (LERP)

  **Форма вызова [`glm_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23621):**

  ```lm2
  math\linear\cglm\quat_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-659) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  Источник: [quat.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-648) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-659) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fde879c02479b968).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23630)

  интерполирует между двумя кватернионами, используя линейную интерполяцию (LERP)

  **Форма вызова [`glm_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23630):**

  ```lm2
  math\linear\cglm\quat_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-674) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  Источник: [quat.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-663) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-674) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4a32d13c23b79a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23640)

  интерполирует между двумя кватернионами, выбирая кратчайший путь вращения, используя нормализованную линейную интерполяцию (NLERP)

  **Форма вызова [`glm_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23640):**

  ```lm2
  math\linear\cglm\quat_nlerp(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-690) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  Источник: [quat.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-678) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-690) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc1041796f792580).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23649)

  интерполирует между двумя кватернионами, используя сферическую линейную интерполяцию (SLERP)

  **Форма вызова [`glm_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23649):**

  ```lm2
  math\linear\cglm\quat_slerp(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-712) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  Источник: [quat.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-701) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-712) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c311331999ed46f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23658)

  интерполирует между двумя кватернионами, используя сферическую линейную интерполяцию (SLERP) и всегда выбирает длинный путь

  **Форма вызова [`glm_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23658):**

  ```lm2
  math\linear\cglm\quat_slerp_longest(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-757) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  Источник: [quat.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-746) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fquat.h&lang=ru#line-757) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cd2cdfb547532ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23604)

  **Форма вызова [`glmc_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23604):**

  ```lm2
  math\linear\cglm\glmc_quat_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-169)

  Источник: [quat.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa0ec3ebea31c458).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23612)

  **Форма вызова [`glmc_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23612):**

  ```lm2
  math\linear\cglm\glmc_quat_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-175)

  Источник: [quat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:23595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23595) · [quat.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d350a94e75f00742).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23671)

  **Форма вызова [`glmc_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23671):**

  ```lm2
  math\linear\cglm\glmc_quat_nlerp(input_q input_r input_t input_dest)
  ```

  **Реализация C:** [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-181)

  Источник: [quat.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:23662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23662) · [quat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9463e80fb690d993).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23679)

  **Форма вызова [`glmc_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23679):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp(input_q input_r input_t input_dest)
  ```

  **Реализация C:** [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-187)

  Источник: [quat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:23662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23662) · [quat.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f2e414bb6d13c8ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23687)

  **Форма вызова [`glmc_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23687):**

  ```lm2
  math\linear\cglm\glmc_quat_slerp_longest(input_q input_r input_t input_dest)
  ```

  **Реализация C:** [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-193)

  Источник: [quat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fquat.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:23662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23662) · [quat.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fquat.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4be63a38e6e90f44).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23747)

  **Форма вызова [`glms_quat_lerp`](../../docs/core_catalog/bindings/math.lm2#L23747):**

  ```lm2
  math\linear\cglm\glms_quat_lerp(input_from input_to input_t)
  ```

  <a id="worked-capi_71b3229d8e8a0452"></a>
  **Пример на LMX · `glms_quat_lerp`**

  Соберём входные данные для `glms_quat_lerp` в одном описании метода.

  ```lm2
  ReadGlmsQuatLerp:
      from :math\linear\cglm\versors
      to :math\linear\cglm\versors
      t :float
      return: math\linear\cglm\versors
      run:
          return: math\linear\cglm\glms_quat_lerp(from to t)
  ```

  При вызове `run` получим значение типа `versors`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-403) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  Источник: [quat.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-403) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739) · [quat.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-396) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_71b3229d8e8a0452).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23755)

  **Форма вызова [`glms_quat_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23755):**

  ```lm2
  math\linear\cglm\glms_quat_lerpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  Источник: [quat.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739) · [quat.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-413) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2261fd39ba081ea4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23765)

  **Форма вызова [`glms_quat_nlerp`](../../docs/core_catalog/bindings/math.lm2#L23765):**

  ```lm2
  math\linear\cglm\glms_quat_nlerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  Источник: [quat.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-438) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739) · [quat.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-431) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8d76681b9dcc9ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23773)

  **Форма вызова [`glms_quat_slerp`](../../docs/core_catalog/bindings/math.lm2#L23773):**

  ```lm2
  math\linear\cglm\glms_quat_slerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-455) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  Источник: [quat.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-455) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739) · [quat.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-448) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc561607a833b8f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23781)

  **Форма вызова [`glms_quat_slerp_longest`](../../docs/core_catalog/bindings/math.lm2#L23781):**

  ```lm2
  math\linear\cglm\glms_quat_slerp_longest(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-472) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  Источник: [quat.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-472) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739) · [quat.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fquat.h&lang=ru#line-465) · [Адаптер LMX: math.lm2:23739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7732a902f407a53b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Кватернион](https://ru.wikipedia.org/wiki/%D0%9A%D0%B2%D0%B0%D1%82%D0%B5%D1%80%D0%BD%D0%B8%D0%BE%D0%BD) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
