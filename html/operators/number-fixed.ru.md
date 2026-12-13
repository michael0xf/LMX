# Арифметика с фиксированной точкой

Арифметика с фиксированной точкой — библиотека libfixmath.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `number\fixed`.

В формате Q16.16 одна единица кодируется целым `65536`: значение получается делением кода на `65536`. Для ввода и вывода используйте операции преобразования, а для вычислений — арифметику `fix16`, которая сохраняет этот масштаб.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libfixmath | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/number.lm2#L12437) | Знаковая арифметика с фиксированной точкой 16.16. |

## Содержание

- [Преобразование и форматирование](#purpose-conversion)
- [Сравнение и классификация чисел](#purpose-comparison)
- [Арифметика](#purpose-arithmetic)
- [Битовые операции и сдвиги](#purpose-bits)
- [Округление и точность](#purpose-rounding)
- [Тригонометрические функции](#purpose-trigonometry)
- [Степени, корни и специальные функции](#purpose-transcendental)
- [Контексты, память и диагностика](#purpose-context)

<a id="purpose-conversion"></a>
## Преобразование и форматирование

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `value` | Преобразуемое значение; Q16.16 хранит число, умноженное на 65536. |
| `degrees`, `radians` | Угол в указанных единицах, представленный как Q16.16. |
| `buf`, `decimals` | Текстовый буфер и число знаков после точки при форматировании. |

- [`number\fixed\fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12536)

  **Форма вызова [`fix16_deg_to_rad`](../../docs/core_catalog/bindings/number.lm2#L12536):**

  ```lm2
  number\fixed\libfixmath\fix16_deg_to_rad(input_degrees)
  ```

  **Реализация в заголовке:** [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12531)

  Источник: [fix16.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12531)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_4ced96fa229099f7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:205 (libfixmath: fix16_deg_to_rad)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:12531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12531)

- [`number\fixed\fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12457)

  **Форма вызова [`fix16_from_dbl`](../../docs/core_catalog/bindings/number.lm2#L12457):**

  ```lm2
  number\fixed\libfixmath\fix16_from_dbl(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12452)

  Источник: [fix16.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12452)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0b74335b08296221).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:85 (libfixmath: fix16_from_dbl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12452)

- [`number\fixed\fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12754)

  **Форма вызова [`fix16_from_float`](../../docs/core_catalog/bindings/number.lm2#L12754):**

  ```lm2
  number\fixed\libfixmath\fix16_from_float(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12749)

  Источник: [fix16.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12749)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_cb945eb05321070c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:76 (libfixmath: fix16_from_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:12749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12749)

- [`number\fixed\fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12788)

  function преобразования между fix16_t и float/integer. Они встроены, чтобы позволить compiler оптимизировать постоянные числа.

  **Форма вызова [`fix16_from_int`](../../docs/core_catalog/bindings/number.lm2#L12788):**

  ```lm2
  number\fixed\libfixmath\fix16_from_int(input_a)
  ```

  <a id="worked-capi_cd4c00569622717f"></a>
  **Пример на LMX · `fix16_from_int`**

  Соберём входные данные для `fix16_from_int` в одном описании метода.

  ```lm2
  ReadFix16FromInt:
      int: a
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_from_int(a)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12781)

  Источник: [fix16.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-54) · [Адаптер LMX: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12781) · [fix16.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12781)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_cd4c00569622717f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:57 (libfixmath: fix16_from_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:12781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12781)

- [`number\fixed\fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12447)

  Преобразовать string в значение fix16_t. Игнорирует пробелы в начале и конце. Возвращает fix16_overflow, если значение слишком велико или имеются мусорные символы.

  **Форма вызова [`fix16_from_str`](../../docs/core_catalog/bindings/number.lm2#L12447):**

  ```lm2
  number\fixed\libfixmath\fix16_from_str(input_buf)
  ```

  **Реализация C:** [fix16_str.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-76)

  Источник: [fix16.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:12440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12440) · [fix16.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-244) · [Адаптер LMX: number.lm2:12440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12440)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_98f8c7b426021d21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:244 (libfixmath: fix16_from_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-244) · [Адаптер LMX: number.lm2:12440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12440)

- [`number\fixed\fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12667)

  **Форма вызова [`fix16_rad_to_deg`](../../docs/core_catalog/bindings/number.lm2#L12667):**

  ```lm2
  number\fixed\libfixmath\fix16_rad_to_deg(input_radians)
  ```

  **Реализация в заголовке:** [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201) · [Адаптер LMX: number.lm2:12662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12662)

  Источник: [fix16.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201) · [Адаптер LMX: number.lm2:12662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12662)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0b3b143c38652344).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:201 (libfixmath: fix16_rad_to_deg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-201) · [Адаптер LMX: number.lm2:12662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12662)

- [`number\fixed\fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12477)

  **Форма вызова [`fix16_to_dbl`](../../docs/core_catalog/bindings/number.lm2#L12477):**

  ```lm2
  number\fixed\libfixmath\fix16_to_dbl(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12472)

  Источник: [fix16.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12472)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c269317eb1c9bd72).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:59 (libfixmath: fix16_to_dbl)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:12472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12472)

- [`number\fixed\fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12486)

  **Форма вызова [`fix16_to_float`](../../docs/core_catalog/bindings/number.lm2#L12486):**

  ```lm2
  number\fixed\libfixmath\fix16_to_float(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:12481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12481)

  Источник: [fix16.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:12481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12481)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1dd2bf772f44f74d).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:58 (libfixmath: fix16_to_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:12481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12481)

- [`number\fixed\fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12495)

  **Форма вызова [`fix16_to_int`](../../docs/core_catalog/bindings/number.lm2#L12495):**

  ```lm2
  number\fixed\libfixmath\fix16_to_int(input_a)
  ```

  **Реализация в заголовке:** [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12490)

  Источник: [fix16.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12490)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_52b512171b319b92).

  **По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:61 (libfixmath: fix16_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:12490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12490)

- [`number\fixed\fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12848)

  Преобразуйте значение fix16_t в string. Требуемая длина buffer для самых больших значений — 13 byte.

  **Форма вызова [`fix16_to_str`](../../docs/core_catalog/bindings/number.lm2#L12848):**

  ```lm2
  number\fixed\libfixmath\fix16_to_str(input_value input_buf input_decimals)
  ```

  **Реализация C:** [fix16_str.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_str.c&lang=ru#line-44)

  Источник: [fix16.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12839) · [fix16.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12839)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1cde697f21d1a5fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:238 (libfixmath: fix16_to_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:12839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12839)

<a id="example-capi_1dd2bf772f44f74d"></a>
### Пример на LMX · `fix16_to_float`

Формат Q16.16 отводит 16 двоичных разрядов под дробную часть. Переведём целую запись 98304 в вещественное значение.

```lm2
DecodeFixed:
    return: float
    run:
        number\fixed\libfixmath\fix16_t: encoded := 98304
        return: number\fixed\libfixmath\fix16_to_float(encoded)
```

Деление на 65536 даёт 1,5. Именно это значение вернёт преобразование.

[`fix16_to_float`](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1dd2bf772f44f74d) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L48) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_libfixmath.help.lm2#L61)

**Практические примеры**

- [Длина вектора в фиксированной точке](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#scenario-more_science_fixed_point_distance)

<a id="purpose-comparison"></a>
## Сравнение и классификация чисел

**Аргументы:** `x`, `y`, `lo`, `hi` — Значения Q16.16 для сравнения; `lo`/`hi` задают границы clamp.

- [`number\fixed\fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12720)

  **Форма вызова [`fix16_clamp`](../../docs/core_catalog/bindings/number.lm2#L12720):**

  ```lm2
  number\fixed\libfixmath\fix16_clamp(input_x input_lo input_hi)
  ```

  **Реализация в заголовке:** [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:12711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12711)

  Источник: [fix16.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:12711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12711)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_bfe4e31e1a1a5f32).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:116 (libfixmath: fix16_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:12711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12711)

- [`number\fixed\fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12731)

  **Форма вызова [`fix16_max`](../../docs/core_catalog/bindings/number.lm2#L12731):**

  ```lm2
  number\fixed\libfixmath\fix16_max(input_x input_y)
  ```

  <a id="worked-capi_f1fe33966d5d494f"></a>
  **Пример на LMX · `fix16_max`**

  Соберём входные данные для `fix16_max` в одном описании метода.

  ```lm2
  ReadFix16Max:
      number\fixed\libfixmath\fix16_t: x
      number\fixed\libfixmath\fix16_t: y
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_max(x y)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

  Источник: [fix16.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f1fe33966d5d494f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:114 (libfixmath: fix16_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

- [`number\fixed\fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12737)

  **Форма вызова [`fix16_min`](../../docs/core_catalog/bindings/number.lm2#L12737):**

  ```lm2
  number\fixed\libfixmath\fix16_min(input_x input_y)
  ```

  **Реализация в заголовке:** [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

  Источник: [fix16.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_b5ca9808dbb2600b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:112 (libfixmath: fix16_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

<a id="purpose-arithmetic"></a>
## Арифметика

Обычные и насыщающие варианты различаются обработкой переполнения. При выборе операции учитывайте, нужен ли код переполнения или ограничение результата допустимой границей.

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `x`, `y`, `inArg0`, `inArg1` | Операнды `fix16_*` имеют формат Q16.16; результат сохраняет этот формат. |
| `inFract` | Вес `fix16_lerp8/16/32` хранится в 8/16/32 дробных битах. В `fract32_*` это беззнаковая 32-битная доля. |
| `inVal` | В `fract32_smul/usmul` — обычное целое, умножаемое на долю; результат также целый. |
| `in` | В `fix_abs` — исходное знаковое представление; возвращается его беззнаковый модуль. |

- [`number\fixed\fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12679)

  Макрос для определения константных значений fix16_t. Вышеуказанные function нельзя использовать, например. инициализаторы глобальных переменных, и их имена также довольно длинные. Этот макрос полезен для констант, связанных с кодом, например. F16(1.234).

  **Форма вызова [`fix16_abs`](../../docs/core_catalog/bindings/number.lm2#L12679):**

  ```lm2
  number\fixed\libfixmath\fix16_abs(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что argument вычисляется несколько раз, и в противном случае его следует использовать только для постоянных значений. Для преобразований во время выполнения используйте приведенные выше function.

  </details>

  **Реализация в заголовке:** [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  Источник: [fix16.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-95) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671) · [fix16.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f581149da0d44ac4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:106 (libfixmath: fix16_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

- [`number\fixed\fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12508)

  Вычитание и сложение с обнаружением переполнения. Версии без обнаружения переполнения встроены в заголовок.

  **Форма вызова [`fix16_add`](../../docs/core_catalog/bindings/number.lm2#L12508):**

  ```lm2
  number\fixed\libfixmath\fix16_add(input_a input_b)
  ```

  **Реализация C:** [fix16.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-9)

  **Реализация в заголовке:** [fix16.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

  Источник: [fix16.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-5) · [fix16.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_be05e5e850bf4240).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:127 (libfixmath: fix16_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

- [`number\fixed\fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12576)

  Делит первое заданное значение fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_div`](../../docs/core_catalog/bindings/number.lm2#L12576):**

  ```lm2
  number\fixed\libfixmath\fix16_div(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Альтернативная реализация 32-bit fix16_div. Самый быстрый, например. Атмел AVR.
  При этом деление выполняется вручную и поэтому подходит для процессоров, у которых нет аппаратного разделения.

  </details>

  **Реализация C — варианты исходников:** [fix16.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-293) · [fix16.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-379)

  Источник: [fix16.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-374) · [fix16.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_472d068a83364174).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:142 (libfixmath: fix16_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

- [`number\fixed\fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12803)

  **Форма вызова [`fix16_lerp16`](../../docs/core_catalog/bindings/number.lm2#L12803):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp16(input_inArg0 input_inArg1 input_inFract)
  ```

  **Реализация C:** [fix16.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-510)

  Источник: [fix16.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:12793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12793)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_55ece7578072760e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:163 (libfixmath: fix16_lerp16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:12793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12793)

- [`number\fixed\fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12818)

  **Форма вызова [`fix16_lerp32`](../../docs/core_catalog/bindings/number.lm2#L12818):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp32(input_inArg0 input_inArg1 input_inFract)
  ```

  **Реализация C:** [fix16.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-518)

  Источник: [fix16.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:12808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12808)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5dcf640c7bc03370).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:164 (libfixmath: fix16_lerp32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:12808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12808)

- [`number\fixed\fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12834)

  Возвращает линейную интерполяцию: (inArg0 * (1 - inFract)) + (inArg1 * inFract)

  **Форма вызова [`fix16_lerp8`](../../docs/core_catalog/bindings/number.lm2#L12834):**

  ```lm2
  number\fixed\libfixmath\fix16_lerp8(input_inArg0 input_inArg1 input_inFract)
  ```

  **Реализация C:** [fix16.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-502)

  Источник: [fix16.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:12823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12823) · [fix16.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:12823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12823)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_6a73e0cff94b57dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:162 (libfixmath: fix16_lerp8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:12823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12823)

- [`number\fixed\fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12744)

  Делит первое заданное значение fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_mod`](../../docs/core_catalog/bindings/number.lm2#L12744):**

  ```lm2
  number\fixed\libfixmath\fix16_mod(input_x input_y)
  ```

  **Реализация C:** [fix16.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-475)

  Источник: [fix16.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724) · [fix16.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_498a72045e026dfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:156 (libfixmath: fix16_mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:12724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12724)

- [`number\fixed\fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12583)

  Умножает два заданных значения fix16_t и возвращает результат.

  **Форма вызова [`fix16_mul`](../../docs/core_catalog/bindings/number.lm2#L12583):**

  ```lm2
  number\fixed\libfixmath\fix16_mul(input_inArg0 input_inArg1)
  ```

  **Реализация C — варианты исходников:** [fix16.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-71) · [fix16.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-116) · [fix16.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-177)

  Источник: [fix16.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568) · [fix16.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_dd1cc40a9a41698c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:138 (libfixmath: fix16_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

- [`number\fixed\fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12515)

  Насыщающая арифметика

  **Форма вызова [`fix16_sadd`](../../docs/core_catalog/bindings/number.lm2#L12515):**

  ```lm2
  number\fixed\libfixmath\fix16_sadd(input_a input_b)
  ```

  **Реализация C:** [fix16.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-40)

  Источник: [fix16.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-39) · [fix16.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_42c3fc7a50803630).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:131 (libfixmath: fix16_sadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

- [`number\fixed\fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12590)

  Выполняет насыщенное деление (с защитой от переполнения) первого fix16_t на второе и возвращает результат.

  **Форма вызова [`fix16_sdiv`](../../docs/core_catalog/bindings/number.lm2#L12590):**

  ```lm2
  number\fixed\libfixmath\fix16_sdiv(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обертка вокруг fix16_div для добавления насыщающей арифметики.

  </details>

  **Реализация C:** [fix16.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-459)

  Источник: [fix16.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-458) · [fix16.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_3767905c9b5ab296).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:151 (libfixmath: fix16_sdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

- [`number\fixed\fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12597)

  Выполняет насыщенное умножение (с защитой от переполнения) двух данных fix16_t и возвращает результат.

  **Форма вызова [`fix16_smul`](../../docs/core_catalog/bindings/number.lm2#L12597):**

  ```lm2
  number\fixed\libfixmath\fix16_smul(input_inArg0 input_inArg1)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обертка вокруг fix16_mul для добавления насыщающей арифметики.

  </details>

  **Реализация C:** [fix16.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-258)

  Источник: [fix16.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-257) · [fix16.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_18cdc5209b5d00e9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:147 (libfixmath: fix16_smul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:12568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12568)

- [`number\fixed\fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12707)

  Возвращает квадрат заданного fix16_t.

  **Форма вызова [`fix16_sq`](../../docs/core_catalog/bindings/number.lm2#L12707):**

  ```lm2
  number\fixed\libfixmath\fix16_sq(input_x)
  ```

  <a id="worked-capi_0516cccff336be1e"></a>
  **Пример на LMX · `fix16_sq`**

  Соберём входные данные для `fix16_sq` в одном описании метода.

  ```lm2
  ReadFix16Sq:
      number\fixed\libfixmath\fix16_t: x
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_sq(x)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  Источник: [fix16.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-214) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671) · [fix16.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0516cccff336be1e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:216 (libfixmath: fix16_sq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-216) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

- [`number\fixed\fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12521)

  **Форма вызова [`fix16_ssub`](../../docs/core_catalog/bindings/number.lm2#L12521):**

  ```lm2
  number\fixed\libfixmath\fix16_ssub(input_a input_b)
  ```

  **Реализация C:** [fix16.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-51)

  Источник: [fix16.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c0e4bdc947968493).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:132 (libfixmath: fix16_ssub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

- [`number\fixed\fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12527)

  **Форма вызова [`fix16_sub`](../../docs/core_catalog/bindings/number.lm2#L12527):**

  ```lm2
  number\fixed\libfixmath\fix16_sub(input_a input_b)
  ```

  **Реализация C:** [fix16.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.c&lang=ru#line-25)

  **Реализация в заголовке:** [fix16.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

  Источник: [fix16.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_0844185161ffa34f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:128 (libfixmath: fix16_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:12499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12499)

- [`number\fixed\fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12658)

  **Форма вызова [`fix_abs`](../../docs/core_catalog/bindings/number.lm2#L12658):**

  ```lm2
  number\fixed\libfixmath\fix_abs(input_in)
  ```

  **Реализация в заголовке:** [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12653)

  Источник: [fix16.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12653)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_1a4383b698cc066d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:246 (libfixmath: fix_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:12653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12653)

- [`number\fixed\fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12776)

  Инвертирует заданную дробь, меняя местами числитель и знаменатель.

  **Форма вызова [`fract32_invert`](../../docs/core_catalog/bindings/number.lm2#L12776):**

  ```lm2
  number\fixed\libfixmath\fract32_invert(input_inFract)
  ```

  **Реализация C:** [fract32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-27)

  Источник: [fract32.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-24) · [Адаптер LMX: number.lm2:12769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12769) · [fract32.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-26) · [Адаптер LMX: number.lm2:12769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12769)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_2ba7596543c72b46).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fract32.h:26 (libfixmath: fract32_invert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-26) · [Адаптер LMX: number.lm2:12769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12769)

- [`number\fixed\fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12863)

  Выполняет насыщенное (с защитой от переполнения) умножение двух заданных дробей и возвращает результат в виде integer со знаком.

  **Форма вызова [`fract32_smul`](../../docs/core_catalog/bindings/number.lm2#L12863):**

  ```lm2
  number\fixed\libfixmath\fract32_smul(input_inVal input_inFract)
  ```

  **Реализация C:** [fract32.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-36)

  Источник: [fract32.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-33) · [Адаптер LMX: number.lm2:12853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12853) · [fract32.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-35) · [Адаптер LMX: number.lm2:12853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12853)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c700a5e255bdb3df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fract32.h:35 (libfixmath: fract32_smul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-35) · [Адаптер LMX: number.lm2:12853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12853)

- [`number\fixed\fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12878)

  Выполняет unsigned насыщенное умножение (с защитой от переполнения) двух заданных дробей и возвращает результат в виде integer без знака.

  **Форма вызова [`fract32_usmul`](../../docs/core_catalog/bindings/number.lm2#L12878):**

  ```lm2
  number\fixed\libfixmath\fract32_usmul(input_inVal input_inFract)
  ```

  **Реализация C:** [fract32.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-32)

  Источник: [fract32.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-29) · [Адаптер LMX: number.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12868) · [fract32.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-31) · [Адаптер LMX: number.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12868)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_3bb07d635308c741).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fract32.h:31 (libfixmath: fract32_usmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-31) · [Адаптер LMX: number.lm2:12868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12868)

<a id="purpose-bits"></a>
## Битовые операции и сдвиги

**Аргументы:** `inVal` — Беззнаковое целое для `uint32_log2`; результат — целая часть двоичного логарифма.

- [`number\fixed\uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12902)

  Выполняет unsigned log-base2 для указанного integer без знака и возвращает результат.

  **Форма вызова [`uint32_log2`](../../docs/core_catalog/bindings/number.lm2#L12902):**

  ```lm2
  number\fixed\libfixmath\uint32_log2(input_inVal)
  ```

  <a id="worked-capi_f94f26a077d4e61b"></a>
  **Пример на LMX · `uint32_log2`**

  Сверим ответ `uint32_log2` с контрольным значением `expected` того же типа.

  ```lm2
  uint32_t: observed := number\fixed\libfixmath\uint32_log2(inVal)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [uint32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.c&lang=ru#line-5)

  Источник: [uint32.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=ru#line-15) · [Адаптер LMX: number.lm2:12896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12896) · [uint32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=ru#line-17) · [Адаптер LMX: number.lm2:12896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12896)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f94f26a077d4e61b).

  **По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: uint32.h:17 (libfixmath: uint32_log2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Fuint32.h&lang=ru#line-17) · [Адаптер LMX: number.lm2:12896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12896)

<a id="purpose-rounding"></a>
## Округление и точность

**Аргументы:** `x` — Значение Q16.16; floor/ceil возвращают целое значение, по-прежнему закодированное как Q16.16.

- [`number\fixed\fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12684)

  **Форма вызова [`fix16_ceil`](../../docs/core_catalog/bindings/number.lm2#L12684):**

  ```lm2
  number\fixed\libfixmath\fix16_ceil(input_x)
  ```

  <a id="worked-capi_5c0074ee8322ff16"></a>
  **Пример на LMX · `fix16_ceil`**

  Соберём входные данные для `fix16_ceil` в одном описании метода.

  ```lm2
  ReadFix16Ceil:
      number\fixed\libfixmath\fix16_t: x
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_ceil(x)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  Источник: [fix16.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5c0074ee8322ff16).

  **По теме:** [DevDocs: ceil (связанная операция C)](https://devdocs.io/c/numeric/math/ceil) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:110 (libfixmath: fix16_ceil)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

- [`number\fixed\fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12689)

  **Форма вызова [`fix16_floor`](../../docs/core_catalog/bindings/number.lm2#L12689):**

  ```lm2
  number\fixed\libfixmath\fix16_floor(input_x)
  ```

  **Реализация в заголовке:** [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  Источник: [fix16.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_c3a4ffc35ab3cc8a).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:108 (libfixmath: fix16_floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

<a id="purpose-trigonometry"></a>
## Тригонометрические функции

| Аргументы | Назначение и использование |
| --- | --- |
| `inAngle` | Угол в радианах, представленный как Q16.16. |
| `inValue`, `inX`, `inY` | Аргумент обратной тригонометрической функции либо координаты atan2; результат — радианы в Q16.16. |

- [`number\fixed\fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12607)

  Возвращает арккосинус заданного fix16_t.

  **Форма вызова [`fix16_acos`](../../docs/core_catalog/bindings/number.lm2#L12607):**

  ```lm2
  number\fixed\libfixmath\fix16_acos(input_inValue)
  ```

  **Реализация C:** [fix16_trig.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-156)

  Источник: [fix16.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-188) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601) · [fix16.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-190) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_6054a6a29935a63c).

  **По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:190 (libfixmath: fix16_acos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-190) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

- [`number\fixed\fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12613)

  Возвращает арксинус заданного fix16_t.

  **Форма вызова [`fix16_asin`](../../docs/core_catalog/bindings/number.lm2#L12613):**

  ```lm2
  number\fixed\libfixmath\fix16_asin(input_inValue)
  ```

  **Реализация C:** [fix16_trig.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-134)

  Источник: [fix16.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601) · [fix16.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_30833f9368e6b123).

  **По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:186 (libfixmath: fix16_asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

- [`number\fixed\fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12619)

  Возвращает арктангенс заданного fix16_t.

  **Форма вызова [`fix16_atan`](../../docs/core_catalog/bindings/number.lm2#L12619):**

  ```lm2
  number\fixed\libfixmath\fix16_atan(input_inValue)
  ```

  **Реализация C:** [fix16_trig.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-230)

  Источник: [fix16.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601) · [fix16.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_2eb2d97760baedd6).

  **По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:194 (libfixmath: fix16_atan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

- [`number\fixed\fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12649)

  Возвращает арктангенс inY/inX..

  **Форма вызова [`fix16_atan2`](../../docs/core_catalog/bindings/number.lm2#L12649):**

  ```lm2
  number\fixed\libfixmath\fix16_atan2(input_inY input_inX)
  ```

  **Реализация C:** [fix16_trig.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-161)

  Источник: [fix16.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-196) · [Адаптер LMX: number.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12641) · [fix16.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-198) · [Адаптер LMX: number.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12641)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_faa89674796e4407).

  **По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:198 (libfixmath: fix16_atan2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-198) · [Адаптер LMX: number.lm2:12641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12641)

- [`number\fixed\fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12546)

  Возвращает косинус заданного fix16_t.

  **Форма вызова [`fix16_cos`](../../docs/core_catalog/bindings/number.lm2#L12546):**

  ```lm2
  number\fixed\libfixmath\fix16_cos(input_inAngle)
  ```

  <a id="worked-capi_f2280b5d9af141f7"></a>
  **Пример на LMX · `fix16_cos`**

  Соберём входные данные для `fix16_cos` в одном описании метода.

  ```lm2
  ReadFix16Cos:
      number\fixed\libfixmath\fix16_t: inAngle
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_cos(inAngle)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fix16_trig.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-118)

  Источник: [fix16.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-176) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540) · [fix16.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_f2280b5d9af141f7).

  **По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:178 (libfixmath: fix16_cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

- [`number\fixed\fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12552)

  Возвращает синус заданного fix16_t.

  **Форма вызова [`fix16_sin`](../../docs/core_catalog/bindings/number.lm2#L12552):**

  ```lm2
  number\fixed\libfixmath\fix16_sin(input_inAngle)
  ```

  **Реализация C:** [fix16_trig.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-56)

  Источник: [fix16.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-172) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540) · [fix16.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-174) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_fec4d45ce59e88c5).

  **По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:174 (libfixmath: fix16_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-174) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

- [`number\fixed\fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12558)

  Возвращает синус заданного fix16_t.

  **Форма вызова [`fix16_sin_parabola`](../../docs/core_catalog/bindings/number.lm2#L12558):**

  ```lm2
  number\fixed\libfixmath\fix16_sin_parabola(input_inAngle)
  ```

  **Реализация C:** [fix16_trig.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-23)

  Источник: [fix16.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540) · [fix16.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-170) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_e120abc61c965d4c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:170 (libfixmath: fix16_sin_parabola)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-170) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

- [`number\fixed\fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12564)

  Возвращает тангенс заданного fix16_t.

  **Форма вызова [`fix16_tan`](../../docs/core_catalog/bindings/number.lm2#L12564):**

  ```lm2
  number\fixed\libfixmath\fix16_tan(input_inAngle)
  ```

  **Реализация C:** [fix16_trig.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_trig.c&lang=ru#line-125)

  Источник: [fix16.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540) · [fix16.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_8627d20720866ff6).

  **По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:182 (libfixmath: fix16_tan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:12540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12540)

<a id="purpose-transcendental"></a>
## Степени, корни и специальные функции

**Аргументы:** `inValue`, `x` — Аргумент exp/log/sqrt в Q16.16; результат имеет тот же формат.

- [`number\fixed\fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12625)

  Возвращает показатель степени (e^) заданного fix16_t.

  **Форма вызова [`fix16_exp`](../../docs/core_catalog/bindings/number.lm2#L12625):**

  ```lm2
  number\fixed\libfixmath\fix16_exp(input_inValue)
  ```

  <a id="worked-capi_e5be00fd202178d4"></a>
  **Пример на LMX · `fix16_exp`**

  Соберём входные данные для `fix16_exp` в одном описании метода.

  ```lm2
  ReadFix16Exp:
      number\fixed\libfixmath\fix16_t: inValue
      return: number\fixed\libfixmath\fix16_t
      run:
          return: number\fixed\libfixmath\fix16_exp(inValue)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fix16_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-17)

  Источник: [fix16.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601) · [fix16.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-221) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_e5be00fd202178d4).

  **По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:221 (libfixmath: fix16_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-221) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

- [`number\fixed\fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12631)

  Возвращает натуральный логарифм заданного значения fix16_t.

  **Форма вызова [`fix16_log`](../../docs/core_catalog/bindings/number.lm2#L12631):**

  ```lm2
  number\fixed\libfixmath\fix16_log(input_inValue)
  ```

  **Реализация C:** [fix16_exp.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-73)

  Источник: [fix16.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-223) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601) · [fix16.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-225) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_bd92956fb2a056d2).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:225 (libfixmath: fix16_log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-225) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

- [`number\fixed\fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12695)

  Возвращает базовый логарифм 2 заданного fix16_t.

  **Форма вызова [`fix16_log2`](../../docs/core_catalog/bindings/number.lm2#L12695):**

  ```lm2
  number\fixed\libfixmath\fix16_log2(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет базу журнала входных данных 2.
  Обратите внимание, что отрицательные входные данные недействительны! (вернёт fix16_overflow, поскольку исключений нет)

  т. е. 2 к выходной мощности = входной.
  Это эквивалентно function log или ln, за исключением того, что вместо базы 10 или базы e используется база 2.
  Это полезно, поскольку подобные двоичные вещи легко вычисляются двоичными устройствами, такими как современные микропроцессоры.

  Это можно использовать как вспомогательную function для вычисления степеней с нецелыми степенями и/или основаниями.

  </details>

  **Реализация C:** [fix16_exp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-177)

  Источник: [fix16_exp.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-167) · [fix16.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-227) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_ea6f20bd7953971d).

  **По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:229 (libfixmath: fix16_log2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-229) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

- [`number\fixed\fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12701)

  Возвращает насыщенный логарифм 2 по основанию заданного fix16_t.

  **Форма вызова [`fix16_slog2`](../../docs/core_catalog/bindings/number.lm2#L12701):**

  ```lm2
  number\fixed\libfixmath\fix16_slog2(input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это оболочка для fix16_log2, реализующая арифметику насыщения.

  </details>

  **Реализация C:** [fix16_exp.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-204)

  Источник: [fix16_exp.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_exp.c&lang=ru#line-201) · [fix16.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-231) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_5ead741d9d33ef88).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:233 (libfixmath: fix16_slog2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:12671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12671)

- [`number\fixed\fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12637)

  Возвращает квадратный корень из заданного значения fix16_t.

  **Форма вызова [`fix16_sqrt`](../../docs/core_catalog/bindings/number.lm2#L12637):**

  ```lm2
  number\fixed\libfixmath\fix16_sqrt(input_inValue)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм квадратного корня напрямую взят из http://en.wikipedia.org/wiki/Methods_of_computing_square_roots#Binary_numeral_system_.28base_2.29. Важным отличием является то, что он разделен на две части, чтобы использовать только 32-битовые операции.

  Обратите внимание, что для отрицательных чисел мы возвращаем -sqrt(-inValue).
  Не уверен, что кто-то полагается на такое поведение, но пока не собираюсь его нарушать. В целом это не сильно замедляет код.

  </details>

  **Реализация C:** [fix16_sqrt.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=ru#line-12)

  Источник: [fix16_sqrt.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16_sqrt.c&lang=ru#line-3) · [fix16.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-210) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_160cee2b171c190d).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fix16.h:212 (libfixmath: fix16_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffix16.h&lang=ru#line-212) · [Адаптер LMX: number.lm2:12601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12601)

  <a id="scenario-more_science_fixed_point_distance"></a>
  **Длина вектора в фиксированной точке**

  Вектор с координатами 3 и 4 хранится в формате Q16.16: целая часть и дробная часть занимают по 16 бит. Вычислим квадрат длины и его квадратный корень.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/number.lm2"

  FixedPointDistance:
      return: int
      run:
          number\fixed\libfixmath\fix16_t: x := number\fixed\fix16_from_int(3)
          number\fixed\libfixmath\fix16_t: y := number\fixed\fix16_from_int(4)
          number\fixed\libfixmath\fix16_t: squared := number\fixed\fix16_add(number\fixed\fix16_mul(x x) number\fixed\fix16_mul(y y))
          number\fixed\libfixmath\fix16_t: length := number\fixed\fix16_sqrt(squared)
          Standard\assert(number\fixed\fix16_to_float(length) = 5.0)
          Standard\puts("Q16.16 vector length = 5")
          return: 0
  ```

  Получаем длину 5 точно для этих входов. Внутри расчёта используются операции фиксированной точки; преобразование в float нужно только для проверки результата.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_point_distance.lm3&lang=ru&ref=main#line-1)

<a id="purpose-context"></a>
## Контексты, память и диагностика

**Аргументы:** `inNumerator`, `inDenominator` — Беззнаковые числитель и знаменатель; `fract32_create` кодирует их отношение как 32-битную дробную долю.

- [`number\fixed\fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12892)

  Создает дробь, используя integer без знака.

  **Результат:** дробь, используя заданные числитель и знаменатель

  **Форма вызова [`fract32_create`](../../docs/core_catalog/bindings/number.lm2#L12892):**

  ```lm2
  number\fixed\libfixmath\fract32_create(input_inNumerator input_inDenominator)
  ```

  <a id="worked-capi_618bdcb3cef9e74d"></a>
  **Пример на LMX · `fract32_create`**

  Соберём входные данные для `fract32_create` в одном описании метода.

  ```lm2
  ReadFract32Create:
      uint32_t: inNumerator
      uint32_t: inDenominator
      return: number\fixed\libfixmath\fract32_t
      run:
          return: number\fixed\libfixmath\fract32_create(inNumerator inDenominator)
  ```

  При вызове `run` получим значение типа `fract32_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fract32.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.c&lang=ru#line-5)

  Источник: [fract32.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-17) · [Адаптер LMX: number.lm2:12883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12883) · [fract32.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-22) · [Адаптер LMX: number.lm2:12883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12883)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmath.ru.md#method-capi_618bdcb3cef9e74d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Число с фиксированной запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D1%84%D0%B8%D0%BA%D1%81%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: fract32.h:22 (libfixmath: fract32_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmath%2Flibfixmath%2Ffract32.h&lang=ru#line-22) · [Адаптер LMX: number.lm2:12883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-12883)

[Все группы операторов](../operators.ru.md)
