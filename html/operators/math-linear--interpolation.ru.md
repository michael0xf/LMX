# Кривые и интерполяция

Кривые и интерполяция — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Интерполяция вычисляет значение между заданными точками или состояниями. Линейные варианты используют концы отрезка; кубические кривые дополнительно используют контрольные точки или касательные. Easing меняет ход параметра интерполяции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8999) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-interpolation"></a>
## Кривые и интерполяция


<a id="family-bezier"></a>
### Кривые Bézier и Hermite

| Аргументы | Назначение и использование |
| --- | --- |
| `p0`, `p1` | Начальное и конечное значения кривой. |
| `c0`, `c1`, `t0`, `t1` | Контрольные значения Bézier либо касательные Hermite в концах кривой. |
| `s`, `prm` | Параметр вдоль кривой; значения 0 и 1 соответствуют её концам. |

- [`math\linear\bezier`](../../docs/core_catalog/bindings/math.lm2#L9749)

  кубическая интерполяция Безье

  **Результат:** Б(ы)

  **Форма вызова [`glm_bezier`](../../docs/core_catalog/bindings/math.lm2#L9749):**

  ```lm2
  math\linear\cglm\bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  <a id="worked-capi_29307a865beabd73"></a>
  **Пример на LMX · `glm_bezier`**

  Измерим отклонение результата `bezier` от опорного значения `reference`.

  ```lm2
  float: observed := math\linear\cglm\bezier(s p0 c0 c1 p1)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Формула:
  B(s) = P0*(1-s)^3 + 3*C0*s*(1-s)^2 + 3*C1*s^2*(1-s) + P1*s^3

  аналогичный результат с использованием матрицы:
  B(s) = glm_smc(t, GLM_BEZIER_MAT, (vec4){p0, c0, c1, p1})

  glm_eq(glm_smc(...), glm_bezier(...))  должен вернуть TRUE.

  </details>

  **Реализация в заголовке:** [bezier.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:9734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9734)

  Источник: [bezier.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:9734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9734) · [bezier.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:9734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9734)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29307a865beabd73).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9711)

  итерационный способ решения кубического уравнения

  **Результат:** parameter для использования в кубическом уравнении

  **Форма вызова [`glm_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9711):**

  ```lm2
  math\linear\cglm\decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  **Реализация в заголовке:** [bezier.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:9696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9696)

  Источник: [bezier.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9696) · [bezier.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:9696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9696)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c8ec3f316a0e57c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\hermite`](../../docs/core_catalog/bindings/math.lm2#L9786)

  кубическая эрмитовая интерполяция

  **Результат:** Ч(а)

  **Форма вызова [`glm_hermite`](../../docs/core_catalog/bindings/math.lm2#L9786):**

  ```lm2
  math\linear\cglm\hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Формула:
  H(s) = P0*(2*s^3 - 3*s^2 + 1) + T0*(s^3 - 2*s^2 + s) + P1*(-2*s^3 + 3*s^2) + T1*(s^3 - s^2)

  аналогичный результат с использованием матрицы:
  H(s) = glm_smc(t, GLM_HERMITE_MAT, (vec4){p0, p1, c0, c1})

  glm_eq(glm_smc(...), glm_hermite(...))  должен вернуть TRUE

  </details>

  **Реализация в заголовке:** [bezier.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:9762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9762)

  Источник: [bezier.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:9762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9762) · [bezier.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fbezier.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:9762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9762)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cb92558ae20ff7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L9758)

  **Форма вызова [`glmc_bezier`](../../docs/core_catalog/bindings/math.lm2#L9758):**

  ```lm2
  math\linear\cglm\glmc_bezier(input_s input_p0 input_c0 input_c1 input_p1)
  ```

  **Реализация C:** [bezier.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=ru#line-13)

  Источник: [bezier.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbezier.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:9734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9734) · [bezier.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2593c52a3e5822fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9720)

  **Форма вызова [`glmc_decasteljau`](../../docs/core_catalog/bindings/math.lm2#L9720):**

  ```lm2
  math\linear\cglm\glmc_decasteljau(input_prm input_p0 input_c0 input_c1 input_p1)
  ```

  **Реализация C:** [bezier.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=ru#line-25)

  Источник: [bezier.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbezier.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:9696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9696) · [bezier.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8f94be680f2e5cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L9775)

  **Форма вызова [`glmc_hermite`](../../docs/core_catalog/bindings/math.lm2#L9775):**

  ```lm2
  math\linear\cglm\glmc_hermite(input_s input_p0 input_t0 input_t1 input_p1)
  ```

  **Реализация C:** [bezier.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=ru#line-19)

  Источник: [bezier.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fbezier.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:9762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9762) · [bezier.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fbezier.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fea9dcbbc8083d2e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-easing"></a>
### Изменение хода параметра

**Аргументы:** `t` — Нормированный ход интерполяции от 0 до 1; функция возвращает изменённый ход с выбранным ускорением и замедлением.

- [`math\linear\ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9849)

  **Форма вызова [`glm_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L9849):**

  ```lm2
  math\linear\cglm\ease_back_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e2c41fc0087091b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9854)

  **Форма вызова [`glm_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L9854):**

  ```lm2
  math\linear\cglm\ease_back_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ed9529cd1c77d82).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9859)

  **Форма вызова [`glm_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L9859):**

  ```lm2
  math\linear\cglm\ease_back_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64d4da028fa691a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9864)

  **Форма вызова [`glm_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L9864):**

  ```lm2
  math\linear\cglm\ease_bounce_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ab87f44eb84bfa3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9869)

  **Форма вызова [`glm_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L9869):**

  ```lm2
  math\linear\cglm\ease_bounce_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87356b61adac1d88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9874)

  **Форма вызова [`glm_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L9874):**

  ```lm2
  math\linear\cglm\ease_bounce_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-283) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5888f5fda82b6fc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9879)

  **Форма вызова [`glm_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L9879):**

  ```lm2
  math\linear\cglm\ease_circ_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_340abdb79e1ad28e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9884)

  **Форма вызова [`glm_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L9884):**

  ```lm2
  math\linear\cglm\ease_circ_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_079ccb46575d1b17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9889)

  **Форма вызова [`glm_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L9889):**

  ```lm2
  math\linear\cglm\ease_circ_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ec57a5dcf1bfbc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9894)

  **Форма вызова [`glm_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L9894):**

  ```lm2
  math\linear\cglm\ease_cubic_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2cafd5ed0cc06366).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9899)

  **Форма вызова [`glm_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L9899):**

  ```lm2
  math\linear\cglm\ease_cubic_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_925b178434509890).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9904)

  **Форма вызова [`glm_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L9904):**

  ```lm2
  math\linear\cglm\ease_cubic_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_200ebe1df9e9bab2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9909)

  **Форма вызова [`glm_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L9909):**

  ```lm2
  math\linear\cglm\ease_elast_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-256) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-256) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-256) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e70b55c5bdfecfd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9914)

  **Форма вызова [`glm_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L9914):**

  ```lm2
  math\linear\cglm\ease_elast_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_306451c26a8c5b6e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9919)

  **Форма вызова [`glm_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L9919):**

  ```lm2
  math\linear\cglm\ease_elast_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54046c1deb313fdc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9924)

  **Форма вызова [`glm_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L9924):**

  ```lm2
  math\linear\cglm\ease_exp_in(input_t)
  ```

  <a id="worked-capi_4fd640ce85d3e725"></a>
  **Пример на LMX · `glm_ease_exp_in`**

  Путь анимации равен 320 пикселям. Как далеко объект продвинется за первую половину времени при экспоненциальном разгоне?

  ```lm2
  float: elapsed := 0.5
  float: pixels := 320.0 * math\linear\cglm\ease_exp_in(elapsed)
  ```

  Пройдена 1/32 пути, то есть 10 пикселей. Основное движение придётся на вторую половину.

  **Реализация в заголовке:** [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fd640ce85d3e725).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9929)

  **Форма вызова [`glm_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L9929):**

  ```lm2
  math\linear\cglm\ease_exp_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_694fde8021ecf69d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9934)

  **Форма вызова [`glm_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L9934):**

  ```lm2
  math\linear\cglm\ease_exp_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6f678a6583d998e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9939)

  **Форма вызова [`glm_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L9939):**

  ```lm2
  math\linear\cglm\ease_linear(input_t)
  ```

  **Реализация в заголовке:** [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6219389120de322e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9944)

  **Форма вызова [`glm_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L9944):**

  ```lm2
  math\linear\cglm\ease_quad_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e8d68f8f14c671a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9949)

  **Форма вызова [`glm_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L9949):**

  ```lm2
  math\linear\cglm\ease_quad_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c8a501157d1fb0f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9954)

  **Форма вызова [`glm_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L9954):**

  ```lm2
  math\linear\cglm\ease_quad_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed96e9c1011e8685).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9959)

  **Форма вызова [`glm_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L9959):**

  ```lm2
  math\linear\cglm\ease_quart_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d65f62c22300ab5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9964)

  **Форма вызова [`glm_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L9964):**

  ```lm2
  math\linear\cglm\ease_quart_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e487cb0bde3c873b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9969)

  **Форма вызова [`glm_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L9969):**

  ```lm2
  math\linear\cglm\ease_quart_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91e7df476906ec14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9974)

  **Форма вызова [`glm_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L9974):**

  ```lm2
  math\linear\cglm\ease_quint_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6f3f42da76bc15).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9979)

  **Форма вызова [`glm_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L9979):**

  ```lm2
  math\linear\cglm\ease_quint_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e96bd090d2c444ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9984)

  **Форма вызова [`glm_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L9984):**

  ```lm2
  math\linear\cglm\ease_quint_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81970078eac2c152).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9989)

  **Форма вызова [`glm_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L9989):**

  ```lm2
  math\linear\cglm\ease_sine_in(input_t)
  ```

  **Реализация в заголовке:** [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d58102802de3b944).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9994)

  **Форма вызова [`glm_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L9994):**

  ```lm2
  math\linear\cglm\ease_sine_inout(input_t)
  ```

  **Реализация в заголовке:** [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dff78f579de98bf8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9999)

  **Форма вызова [`glm_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L9999):**

  ```lm2
  math\linear\cglm\ease_sine_out(input_t)
  ```

  **Реализация в заголовке:** [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fease.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_994741cc757dff8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L10004)

  **Форма вызова [`glmc_ease_back_in`](../../docs/core_catalog/bindings/math.lm2#L10004):**

  ```lm2
  math\linear\cglm\glmc_ease_back_in(input_t)
  ```

  **Реализация C:** [ease.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-145)

  Источник: [ease.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb1e642ad4fd998b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L10009)

  **Форма вызова [`glmc_ease_back_inout`](../../docs/core_catalog/bindings/math.lm2#L10009):**

  ```lm2
  math\linear\cglm\glmc_ease_back_inout(input_t)
  ```

  **Реализация C:** [ease.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-157)

  Источник: [ease.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a4a5b878c8802db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L10014)

  **Форма вызова [`glmc_ease_back_out`](../../docs/core_catalog/bindings/math.lm2#L10014):**

  ```lm2
  math\linear\cglm\glmc_ease_back_out(input_t)
  ```

  **Реализация C:** [ease.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-151)

  Источник: [ease.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93a25bf54226322b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L10019)

  **Форма вызова [`glmc_ease_bounce_in`](../../docs/core_catalog/bindings/math.lm2#L10019):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_in(input_t)
  ```

  **Реализация C:** [ease.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-187)

  Источник: [ease.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0819e51dedbef0f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L10024)

  **Форма вызова [`glmc_ease_bounce_inout`](../../docs/core_catalog/bindings/math.lm2#L10024):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_inout(input_t)
  ```

  **Реализация C:** [ease.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-193)

  Источник: [ease.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6c891f0f0bdbc4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L10029)

  **Форма вызова [`glmc_ease_bounce_out`](../../docs/core_catalog/bindings/math.lm2#L10029):**

  ```lm2
  math\linear\cglm\glmc_ease_bounce_out(input_t)
  ```

  **Реализация C:** [ease.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-181)

  Источник: [ease.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f71402d3b203029).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L10034)

  **Форма вызова [`glmc_ease_circ_in`](../../docs/core_catalog/bindings/math.lm2#L10034):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_in(input_t)
  ```

  **Реализация C:** [ease.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-127)

  Источник: [ease.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf932f397cf10ec5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L10039)

  **Форма вызова [`glmc_ease_circ_inout`](../../docs/core_catalog/bindings/math.lm2#L10039):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_inout(input_t)
  ```

  **Реализация C:** [ease.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-139)

  Источник: [ease.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd0db4061538426e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L10044)

  **Форма вызова [`glmc_ease_circ_out`](../../docs/core_catalog/bindings/math.lm2#L10044):**

  ```lm2
  math\linear\cglm\glmc_ease_circ_out(input_t)
  ```

  **Реализация C:** [ease.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-133)

  Источник: [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f037b60651976f33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L10049)

  **Форма вызова [`glmc_ease_cubic_in`](../../docs/core_catalog/bindings/math.lm2#L10049):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_in(input_t)
  ```

  **Реализация C:** [ease.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-55)

  Источник: [ease.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bdc0cd6fbc1fe19e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L10054)

  **Форма вызова [`glmc_ease_cubic_inout`](../../docs/core_catalog/bindings/math.lm2#L10054):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_inout(input_t)
  ```

  **Реализация C:** [ease.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-67)

  Источник: [ease.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87b2da0faa39f9bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L10059)

  **Форма вызова [`glmc_ease_cubic_out`](../../docs/core_catalog/bindings/math.lm2#L10059):**

  ```lm2
  math\linear\cglm\glmc_ease_cubic_out(input_t)
  ```

  **Реализация C:** [ease.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-61)

  Источник: [ease.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f88584acbf00fe8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L10064)

  **Форма вызова [`glmc_ease_elast_in`](../../docs/core_catalog/bindings/math.lm2#L10064):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_in(input_t)
  ```

  **Реализация C:** [ease.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-163)

  Источник: [ease.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d7a8ee8a67255ec5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L10069)

  **Форма вызова [`glmc_ease_elast_inout`](../../docs/core_catalog/bindings/math.lm2#L10069):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_inout(input_t)
  ```

  **Реализация C:** [ease.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-175)

  Источник: [ease.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93dd516f62b23c29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L10074)

  **Форма вызова [`glmc_ease_elast_out`](../../docs/core_catalog/bindings/math.lm2#L10074):**

  ```lm2
  math\linear\cglm\glmc_ease_elast_out(input_t)
  ```

  **Реализация C:** [ease.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-169)

  Источник: [ease.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57e8c03f2c445542).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L10079)

  **Форма вызова [`glmc_ease_exp_in`](../../docs/core_catalog/bindings/math.lm2#L10079):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_in(input_t)
  ```

  **Реализация C:** [ease.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-109)

  Источник: [ease.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_508323389f518d34).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L10084)

  **Форма вызова [`glmc_ease_exp_inout`](../../docs/core_catalog/bindings/math.lm2#L10084):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_inout(input_t)
  ```

  **Реализация C:** [ease.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-121)

  Источник: [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f438f8228377a74).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L10089)

  **Форма вызова [`glmc_ease_exp_out`](../../docs/core_catalog/bindings/math.lm2#L10089):**

  ```lm2
  math\linear\cglm\glmc_ease_exp_out(input_t)
  ```

  **Реализация C:** [ease.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-115)

  Источник: [ease.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f46f6ec7607d258).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L10094)

  **Форма вызова [`glmc_ease_linear`](../../docs/core_catalog/bindings/math.lm2#L10094):**

  ```lm2
  math\linear\cglm\glmc_ease_linear(input_t)
  ```

  **Реализация C:** [ease.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-13)

  Источник: [ease.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_818f8db0d319d7c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L10099)

  **Пример LMX:**

  ```lm2
  math\linear\cglm\glmc_ease_quad_in(0.0)
  ```

  Ожидаемый результат — `0.0`.

  **Форма вызова [`glmc_ease_quad_in`](../../docs/core_catalog/bindings/math.lm2#L10099):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_in(input_t)
  ```

  **Реализация C:** [ease.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-37)

  Источник: [ease.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_849d06d403a165fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L10104)

  **Форма вызова [`glmc_ease_quad_inout`](../../docs/core_catalog/bindings/math.lm2#L10104):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_inout(input_t)
  ```

  **Реализация C:** [ease.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-49)

  Источник: [ease.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfbf8b6a6aea0863).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L10109)

  **Форма вызова [`glmc_ease_quad_out`](../../docs/core_catalog/bindings/math.lm2#L10109):**

  ```lm2
  math\linear\cglm\glmc_ease_quad_out(input_t)
  ```

  **Реализация C:** [ease.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-43)

  Источник: [ease.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e8d9bfc22649a08).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L10114)

  **Форма вызова [`glmc_ease_quart_in`](../../docs/core_catalog/bindings/math.lm2#L10114):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_in(input_t)
  ```

  **Реализация C:** [ease.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-73)

  Источник: [ease.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c339ed8a1a866186).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L10119)

  **Форма вызова [`glmc_ease_quart_inout`](../../docs/core_catalog/bindings/math.lm2#L10119):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_inout(input_t)
  ```

  **Реализация C:** [ease.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-85)

  Источник: [ease.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bde3b6a92c5d65ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L10124)

  **Форма вызова [`glmc_ease_quart_out`](../../docs/core_catalog/bindings/math.lm2#L10124):**

  ```lm2
  math\linear\cglm\glmc_ease_quart_out(input_t)
  ```

  **Реализация C:** [ease.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-79)

  Источник: [ease.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1622f648633701c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L10129)

  **Форма вызова [`glmc_ease_quint_in`](../../docs/core_catalog/bindings/math.lm2#L10129):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_in(input_t)
  ```

  **Реализация C:** [ease.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-91)

  Источник: [ease.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f248b1495f6ba113).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L10134)

  **Форма вызова [`glmc_ease_quint_inout`](../../docs/core_catalog/bindings/math.lm2#L10134):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_inout(input_t)
  ```

  **Реализация C:** [ease.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-103)

  Источник: [ease.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d2c9a7d1df50ea02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L10139)

  **Форма вызова [`glmc_ease_quint_out`](../../docs/core_catalog/bindings/math.lm2#L10139):**

  ```lm2
  math\linear\cglm\glmc_ease_quint_out(input_t)
  ```

  **Реализация C:** [ease.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-97)

  Источник: [ease.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_07bb368566699afc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L10144)

  **Форма вызова [`glmc_ease_sine_in`](../../docs/core_catalog/bindings/math.lm2#L10144):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_in(input_t)
  ```

  **Реализация C:** [ease.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-19)

  Источник: [ease.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_377144a400ee514f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L10149)

  **Форма вызова [`glmc_ease_sine_inout`](../../docs/core_catalog/bindings/math.lm2#L10149):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_inout(input_t)
  ```

  **Реализация C:** [ease.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-31)

  Источник: [ease.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cc4a623fe9f428a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L10154)

  **Форма вызова [`glmc_ease_sine_out`](../../docs/core_catalog/bindings/math.lm2#L10154):**

  ```lm2
  math\linear\cglm\glmc_ease_sine_out(input_t)
  ```

  **Реализация C:** [ease.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fease.c&lang=ru#line-25)

  Источник: [ease.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [ease.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fease.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba7cbc55a4980a4d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="example-capi_849d06d403a165fa"></a>
#### Пример на LMX · `glmc_ease_quad_in`

Точка должна пройти 100 пикселей с квадратичным ускорением. Найдём её координату в середине интервала времени.

```lm2
AnimatedPosition:
    return: float
    run:
        float: time := 0.5
        float: progress := math\linear\cglm\glmc_ease_quad_in(time)
        return: progress * 100.0
```

Половине времени соответствует четверть пути. Координата равна 25 пикселям.

[`glmc_ease_quad_in`](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_849d06d403a165fa) · [Исходные данные](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/extras_cglm.help.lm2#L58)

**Практические примеры**

- [Шкала прогресса с ограниченными краями](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#scenario-cglm-bounded-progress)
- [Плавное перемещение между двумя отметками](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#scenario-cglm-smooth-motion)

<a id="family-interpolate"></a>
### Интерполяция

| Аргументы | Назначение и использование |
| --- | --- |
| `from`, `to`, `t` | Концы интерполяции и её параметр; 0 выбирает `from`, 1 — `to`. |
| `edge0`, `edge1`, `x` | Границы перехода и значение для `smoothstep`. |
| `s`, `m`, `c` | Параметр кубического полинома, матрица его базиса 4 × 4 и вектор из четырёх коэффициентов. |

- [`math\linear\lerp`](../../docs/core_catalog/bindings/math.lm2#L9539)

  линейная интерполяция между двумя числами

  **Форма вызова [`glm_lerp`](../../docs/core_catalog/bindings/math.lm2#L9539):**

  ```lm2
  math\linear\cglm\lerp(input_from input_to input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [util.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  Источник: [util.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529) · [util.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_744619505f372cd6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\lerpc`](../../docs/core_catalog/bindings/math.lm2#L9547)

  фиксированная линейная интерполяция между двумя числами

  **Форма вызова [`glm_lerpc`](../../docs/core_catalog/bindings/math.lm2#L9547):**

  ```lm2
  math\linear\cglm\lerpc(input_from input_to input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [util.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  Источник: [util.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-221) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529) · [util.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4b83525dc3083b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\smc`](../../docs/core_catalog/bindings/math.lm2#L14726)

  вспомогательная function для вычисления умножения S*M*C для кривых

  **Результат:** Б(ы)

  **Форма вызова [`glm_smc`](../../docs/core_catalog/bindings/math.lm2#L14726):**

  ```lm2
  math\linear\cglm\smc(input_s input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не побуждает вас использовать SMC, а помогает, если вы используете SMC.

  если вы хотите указать S как вектор, используйте более общую function glm_mat4_rmc().

  Пример использования:
  B(s) = glm_smc(s, GLM_BEZIER_MAT, (vec4){p0, c0, c1, p1})

  </details>

  **Реализация в заголовке:** [curve.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:14708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14708)

  Источник: [curve.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:14708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14708) · [curve.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcurve.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:14708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14708)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cad37128030a853b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\smooth`](../../docs/core_catalog/bindings/math.lm2#L10160)

  гладкая интерполяция Эрмита

  **Форма вызова [`glm_smooth`](../../docs/core_catalog/bindings/math.lm2#L10160):**

  ```lm2
  math\linear\cglm\smooth(input_t)
  ```

  <a id="worked-capi_3e51ea6d73151c72"></a>
  **Пример на LMX · `glm_smooth`**

  Найдём середину плавного перехода.

  ```lm2
  float: t := 0.5
  float: weight := math\linear\cglm\smooth(t)
  ```

  При `t = 0.5` вес равен 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: t^2 * (3-2t)

  </details>

  **Реализация в заголовке:** [util.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-264) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  Источник: [util.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844) · [util.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-264) · [Адаптер LMX: math.lm2:9844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e51ea6d73151c72).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L9555)

  плавная интерполяция между двумя числами

  **Форма вызова [`glm_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L9555):**

  ```lm2
  math\linear\cglm\smoothinterp(input_from input_to input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + Smoothstep(t) * (до - от)

  </details>

  **Реализация в заголовке:** [util.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-296) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  Источник: [util.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529) · [util.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-296) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fddfe96e24e427dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L9563)

  фиксированная интерполяция плавного шага между двумя числами

  **Форма вызова [`glm_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L9563):**

  ```lm2
  math\linear\cglm\smoothinterpc(input_from input_to input_t)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + Smoothstep(t) * (до - от)

  </details>

  **Реализация в заголовке:** [util.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  Источник: [util.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529) · [util.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8a3ef94627bef78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\smoothstep`](../../docs/core_catalog/bindings/math.lm2#L9433)

  пороговая function с плавным переходом (согласно спецификации OpenCL)

  **Форма вызова [`glm_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L9433):**

  ```lm2
  math\linear\cglm\smoothstep(input_edge0 input_edge1 input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: t^2 * (3-2t)

  </details>

  **Реализация в заголовке:** [util.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:9423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9423)

  Источник: [util.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:9423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9423) · [util.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Futil.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:9423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_316578ab151b1047).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

  <a id="scenario-cglm-smooth-motion"></a>
  **Плавное перемещение между двумя отметками**

  Перемещаем объект от отметки 10 к отметке 30 за четыре секунды. В первую секунду пройдена четверть времени. Функция smoothstep преобразует эту долю так, чтобы движение начиналось и заканчивалось плавно; lerp переносит полученную долю на координаты.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  SmoothMotion:
      return: int
      run:
          float: elapsed := 1.0
          float: duration := 4.0
          float: fraction := math\linear\smoothstep(0.0 1.0 elapsed / duration)
          float: position := math\linear\lerp(10.0 30.0 fraction)
          Standard\assert(fraction = 0.15625)
          Standard\assert(position = 13.125)
          Standard\assert(math\linear\lerp(10.0 30.0 math\linear\smoothstep(0.0 1.0 0.0)) = 10.0)
          Standard\assert(math\linear\lerp(10.0 30.0 math\linear\smoothstep(0.0 1.0 1.0)) = 30.0)
          Standard\puts("fraction = 0.15625; position = 13.125")
          return: 0
  ```

  Через секунду доля пути равна 0,15625, а координата — 13,125. Начало и конец интервала дают ровно 10 и 30.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-smooth-motion.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fcglm-smooth-motion.lm3&lang=ru&ref=main#line-1)

- [`math\linear\glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L14717)

  **Форма вызова [`glmc_smc`](../../docs/core_catalog/bindings/math.lm2#L14717):**

  ```lm2
  math\linear\cglm\glmc_smc(input_s input_m input_c)
  ```

  **Реализация C:** [curve.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcurve.c&lang=ru#line-13)

  Источник: [curve.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fcurve.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:14708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14708) · [curve.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fcurve.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35b0e2bfa006d019).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_smc`](../../docs/core_catalog/bindings/math.lm2#L14742)

  вспомогательная function для вычисления умножения S*M*C для кривых

  **Результат:** Б(ы)

  **Форма вызова [`glms_smc`](../../docs/core_catalog/bindings/math.lm2#L14742):**

  ```lm2
  math\linear\cglm\glms_smc(input_s input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не побуждает вас использовать SMC, а помогает, если вы используете SMC.

  если вы хотите указать S как вектор, используйте более общую function glm_mat4_rmc().

  Пример использования:
  B(s) = glm_smc(s, GLM_BEZIER_MAT, (vec4){p0, c0, c1, p1})

  </details>

  **Реализация в заголовке:** [curve.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:14731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14731)

  Источник: [curve.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:14731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14731) · [curve.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fcurve.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:14731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14731)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_795f1066e669f2e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
