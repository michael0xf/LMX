# Поиск оптимума и генетические алгоритмы

Поиск оптимума и генетические алгоритмы — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Оптимизатор хранит текущего кандидата и параметры поиска. Задайте функцию оценки, выполните шаги или полный запуск, затем прочитайте найденные параметры. Генетический алгоритм дополнительно использует популяцию, отбор и мутации.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-optimization"></a>
## Поиск оптимума и генетические алгоритмы


<a id="family-dsp-search1d"></a>
### Одномерный поиск

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_u`, `_userdata`, `_direction`, `_minimize` | Функция оценки, её данные и направление поиска: минимум или максимум. |
| `_v0`, `_vn`, `_vp`, `_v_init`, `_step` | Начальная точка/границы и шаг одномерного поиска. |
| `_v`, `_rank`, `_len`, `_descending` | Массив значений, выходной порядок индексов, число элементов и направление сортировки. |
| `_u0`, `_u1` | Значения оценок, между которыми выбирает пороговая функция. |

- [`audio\dsp\optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L15278)

  MODULE : оптимизация

  **Результат:** (_u0 > _u1) если (_minimize == 1) (_u0 < _u1) иначе

  **Форма вызова [`optim_threshold_switch`](../../docs/core_catalog/bindings/audio.lm2#L15278):**

  ```lm2
  audio\dsp\liquid_dsp\optim_threshold_switch(input__u0 input__u1 input__minimize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  переключатель порога оптимизации

  переключатель порога оптимизации

  </details>

  **Реализация C:** [optim.common.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-41)

  Источник: [optim.common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-33) · [liquid.h:10103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10103) · [Адаптер LMX: audio.lm2:15267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15267)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e98ba5f6e6ed4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10115 (liquid_dsp: optim_threshold_switch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10115) · [Адаптер LMX: audio.lm2:15267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15267)

- [`audio\dsp\optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L20655)

  сортировать значения кандидатов по index

  **Форма вызова [`optim_sort`](../../docs/core_catalog/bindings/audio.lm2#L20655):**

  ```lm2
  audio\dsp\liquid_dsp\optim_sort(input__v input__rank input__len input__descending)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сортировать значения по index

  </details>

  **Реализация C:** [optim.common.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-53)

  Источник: [optim.common.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Foptim.common.c&lang=ru#line-48) · [liquid.h:10119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10119) · [Адаптер LMX: audio.lm2:20644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20644)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ef1decf81b95cb33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10124 (liquid_dsp: optim_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10124) · [Адаптер LMX: audio.lm2:20644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20644)

- [`audio\dsp\qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L30353)

  **Форма вызова [`qs1dsearch_copy`](../../docs/core_catalog/bindings/audio.lm2#L30353):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_copy(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-62)

  Источник: [liquid.h:10223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10223) · [Адаптер LMX: audio.lm2:30348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30348)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c249b688db89f04c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10223 (liquid_dsp: qs1dsearch_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10223) · [Адаптер LMX: audio.lm2:30348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30348)

- [`audio\dsp\qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L17956)

  создать object поиска method квазиньютона

  **Форма вызова [`qs1dsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L17956):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_create(input__u input__userdata input__direction)
  ```

  **Реализация C:** [qs1dsearch.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-43)

  Источник: [qs1dsearch.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-42) · [liquid.h:10218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10218) · [Адаптер LMX: audio.lm2:17945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17945)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4fe267c3f3eb04ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10218 (liquid_dsp: qs1dsearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10218) · [Адаптер LMX: audio.lm2:17945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17945)

- [`audio\dsp\qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30376)

  **Форма вызова [`qs1dsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30376):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_destroy(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-68)

  Источник: [liquid.h:10222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10222) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b75fc930a7858480).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10222 (liquid_dsp: qs1dsearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10222) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

- [`audio\dsp\qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L30381)

  **Форма вызова [`qs1dsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L30381):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_execute(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-240)

  Источник: [liquid.h:10230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10230) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_36d8471482c332e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10230 (liquid_dsp: qs1dsearch_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10230) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

- [`audio\dsp\qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L30405)

  **Форма вызова [`qs1dsearch_get_num_steps`](../../docs/core_catalog/bindings/audio.lm2#L30405):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_num_steps(input__q)
  ```

  <a id="worked-capi_ce2b1f1072463abb"></a>
  **Пример на LMX · `qs1dsearch_get_num_steps`**

  Сравним результат `qs1dsearch_get_num_steps` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\qs1dsearch_get_num_steps(_q)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [qs1dsearch.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-245)

  Источник: [liquid.h:10231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10231) · [Адаптер LMX: audio.lm2:30400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30400)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ce2b1f1072463abb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10231 (liquid_dsp: qs1dsearch_get_num_steps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10231) · [Адаптер LMX: audio.lm2:30400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30400)

- [`audio\dsp\qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L30362)

  **Форма вызова [`qs1dsearch_get_opt_u`](../../docs/core_catalog/bindings/audio.lm2#L30362):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_opt_u(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-255)

  Источник: [liquid.h:10233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10233) · [Адаптер LMX: audio.lm2:30357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e6ea4fdc0dfed443).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10233 (liquid_dsp: qs1dsearch_get_opt_u)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10233) · [Адаптер LMX: audio.lm2:30357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30357)

- [`audio\dsp\qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L30367)

  **Форма вызова [`qs1dsearch_get_opt_v`](../../docs/core_catalog/bindings/audio.lm2#L30367):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_get_opt_v(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-250)

  Источник: [liquid.h:10232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10232) · [Адаптер LMX: audio.lm2:30357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30357)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5bea141e2ee8acb4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10232 (liquid_dsp: qs1dsearch_get_opt_v)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10232) · [Адаптер LMX: audio.lm2:30357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30357)

- [`audio\dsp\qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L19537)

  выполнить первоначальный поиск

  **Форма вызова [`qs1dsearch_init`](../../docs/core_catalog/bindings/audio.lm2#L19537):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init(input__q input__v0)
  ```

  **Реализация C:** [qs1dsearch.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-97)

  Источник: [qs1dsearch.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-96) · [liquid.h:10226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10226) · [Адаптер LMX: audio.lm2:19529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7a61d5e36111e1d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10226 (liquid_dsp: qs1dsearch_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10226) · [Адаптер LMX: audio.lm2:19529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19529)

- [`audio\dsp\qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L19565)

  **Форма вызова [`qs1dsearch_init_bounds`](../../docs/core_catalog/bindings/audio.lm2#L19565):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init_bounds(input__q input__vn input__vp)
  ```

  **Реализация C:** [qs1dsearch.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-174)

  Источник: [liquid.h:10228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10228) · [Адаптер LMX: audio.lm2:19556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19556)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_094aa5efabebdfbc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10228 (liquid_dsp: qs1dsearch_init_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10228) · [Адаптер LMX: audio.lm2:19556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19556)

- [`audio\dsp\qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L19552)

  выполнить первоначальный поиск в определенном направлении

  **Форма вызова [`qs1dsearch_init_direction`](../../docs/core_catalog/bindings/audio.lm2#L19552):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_init_direction(input__q input__v_init input__step)
  ```

  **Реализация C:** [qs1dsearch.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-127)

  Источник: [qs1dsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-126) · [liquid.h:10227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10227) · [Адаптер LMX: audio.lm2:19542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19542)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_25b1e0b8637cb419).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10227 (liquid_dsp: qs1dsearch_init_direction)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10227) · [Адаптер LMX: audio.lm2:19542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19542)

- [`audio\dsp\qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L30386)

  **Форма вызова [`qs1dsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L30386):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_print(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-77)

  Источник: [liquid.h:10224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10224) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e65dc547f272989b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10224 (liquid_dsp: qs1dsearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10224) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

- [`audio\dsp\qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L30391)

  **Форма вызова [`qs1dsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L30391):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_reset(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-84)

  Источник: [liquid.h:10225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10225) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d82b41198ef98a33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10225 (liquid_dsp: qs1dsearch_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10225) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

- [`audio\dsp\qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L30396)

  **Форма вызова [`qs1dsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L30396):**

  ```lm2
  audio\dsp\liquid_dsp\qs1dsearch_step(input__q)
  ```

  **Реализация C:** [qs1dsearch.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqs1dsearch.c&lang=ru#line-194)

  Источник: [liquid.h:10229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10229) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_4d87f2665c3ca8da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10229 (liquid_dsp: qs1dsearch_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10229) · [Адаптер LMX: audio.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30371)

<a id="family-dsp-genetic"></a>
### Генетический поиск

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_c`, `_parent`, `_child`, `_p1`, `_p2` | Хромосома и родители/результат копирования, скрещивания или мутации. |
| `_bits_per_trait`, `_num_traits`, `_index`, `_v` | Разрядность признаков, их число, индекс признака и присваиваемое ему значение. |
| `_utility`, `_userdata`, `_minmax` | Функция оценки, пользовательские данные и выбор минимума/максимума. |
| `_population_size`, `_mutation_rate` | Размер популяции и вероятность мутации. |
| `_max_iterations`, `_target_utility`, `_utility_opt` | Лимит итераций, целевая оценка и место для найденной оценки. |

- [`audio\dsp\chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5917)

  копировать внутренние характеристики существующих хромосом (все остальные внутренние parameter должны быть равны)

  **Форма вызова [`chromosome_copy`](../../docs/core_catalog/bindings/audio.lm2#L5917):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_copy(input__parent input__child)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  копировать хромосому

  </details>

  **Реализация C:** [gasearch.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-176)

  Источник: [gasearch.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-175) · [liquid.h:10287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10287) · [Адаптер LMX: audio.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5909)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d18214b273954ff5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10289 (liquid_dsp: chromosome_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10289) · [Адаптер LMX: audio.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5909)

- [`audio\dsp\chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L23623)

  создать object хромосомы, переменные bit/признак

  **Форма вызова [`chromosome_create`](../../docs/core_catalog/bindings/audio.lm2#L23623):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create(input__bits_per_trait input__num_traits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать хромосому с различными bit/признаками

  </details>

  **Реализация C:** [gasearch.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-101)

  Источник: [gasearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-98) · [liquid.h:10276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10276) · [Адаптер LMX: audio.lm2:23615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23615)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0115a0f832a3024b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10277 (liquid_dsp: chromosome_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10277) · [Адаптер LMX: audio.lm2:23615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-23615)

- [`audio\dsp\chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L33476)

  создать object хромосомы, все черты имеют одинаковое разрешение

  **Форма вызова [`chromosome_create_basic`](../../docs/core_catalog/bindings/audio.lm2#L33476):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create_basic(input__num_traits input__bits_per_trait)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать базовую хромосому

  </details>

  **Реализация C:** [gasearch.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-139)

  Источник: [gasearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-136) · [liquid.h:10280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10280) · [Адаптер LMX: audio.lm2:33468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33468)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98d48f5d0a736501).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10281 (liquid_dsp: chromosome_create_basic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10281) · [Адаптер LMX: audio.lm2:33468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33468)

- [`audio\dsp\chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5905)

  создать object хромосомы, клонировав родителя

  **Форма вызова [`chromosome_create_clone`](../../docs/core_catalog/bindings/audio.lm2#L5905):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_create_clone(input__parent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать хромосому, клонируя родителя

  </details>

  **Реализация C:** [gasearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-163)

  Источник: [gasearch.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-162) · [liquid.h:10284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10284) · [Адаптер LMX: audio.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5899)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5a3d0ddd27d1e63d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10285 (liquid_dsp: chromosome_create_clone)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10285) · [Адаптер LMX: audio.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5899)

- [`audio\dsp\chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L11898)

  Полученная хромосома _c представляет собой скрещивание родителей _p1 и _p2 на _threshold.

  **Форма вызова [`chromosome_crossover`](../../docs/core_catalog/bindings/audio.lm2#L11898):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_crossover(input__p1 input__p2 input__c input__threshold)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  скрестить родительские хромосомы и сохранить в дочерней _q: дочернюю хромосому

  </details>

  **Реализация C:** [gasearch.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-302)

  Источник: [gasearch.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-297) · [liquid.h:10316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10316) · [Адаптер LMX: audio.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11886)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fe6de6a38f0e5944).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10317 (liquid_dsp: chromosome_crossover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10317) · [Адаптер LMX: audio.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11886)

- [`audio\dsp\chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5861)

  Уничтожить object хромосомы

  **Форма вызова [`chromosome_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5861):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_destroy(input__c)
  ```

  **Реализация C:** [gasearch.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-186)

  Источник: [liquid.h:10291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10291) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855) · [liquid.h:10292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10292) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5414c3cf3088d77).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10292 (liquid_dsp: chromosome_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10292) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

- [`audio\dsp\chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5895)

  получить количество признаков в хромосоме

  **Форма вызова [`chromosome_get_num_traits`](../../docs/core_catalog/bindings/audio.lm2#L5895):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_get_num_traits(input__c)
  ```

  <a id="worked-capi_35cf56ece392f5a1"></a>
  **Пример на LMX · `chromosome_get_num_traits`**

  Сравним результат `chromosome_get_num_traits` с порогом 16, включая саму границу.

  ```lm2
  uint: measured := audio\dsp\liquid_dsp\chromosome_get_num_traits(_c)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [gasearch.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-195)

  Источник: [liquid.h:10294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10294) · [Адаптер LMX: audio.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5889) · [liquid.h:10295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10295) · [Адаптер LMX: audio.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5889)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_35cf56ece392f5a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10295 (liquid_dsp: chromosome_get_num_traits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10295) · [Адаптер LMX: audio.lm2:5889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5889)

- [`audio\dsp\chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L11924)

  инициализировать хромосому integer значениями

  **Форма вызова [`chromosome_init`](../../docs/core_catalog/bindings/audio.lm2#L11924):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_init(input__c input__v)
  ```

  **Реализация C:** [gasearch.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-238)

  Источник: [gasearch.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-237) · [liquid.h:10306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10306) · [Адаптер LMX: audio.lm2:11916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11916)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cfbc6a9a220c8a4c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10307 (liquid_dsp: chromosome_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10307) · [Адаптер LMX: audio.lm2:11916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11916)

- [`audio\dsp\chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5867)

  Инициализирует хромосому случайным значением

  **Форма вызова [`chromosome_init_random`](../../docs/core_catalog/bindings/audio.lm2#L5867):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_init_random(input__c)
  ```

  **Реализация C:** [gasearch.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-356)

  Источник: [liquid.h:10322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10322) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855) · [liquid.h:10323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10323) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_76b6164353499601).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10323 (liquid_dsp: chromosome_init_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10323) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

- [`audio\dsp\chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L11911)

  инициализировать хромосому значениями с плавающей запятой

  **Форма вызова [`chromosome_initf`](../../docs/core_catalog/bindings/audio.lm2#L11911):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_initf(input__c input__v)
  ```

  **Реализация C:** [gasearch.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-253)

  Источник: [gasearch.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-252) · [liquid.h:10310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10310) · [Адаптер LMX: audio.lm2:11903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11903)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5d326d6322b3a846).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10311 (liquid_dsp: chromosome_initf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10311) · [Адаптер LMX: audio.lm2:11903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11903)

- [`audio\dsp\chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L11950)

  Мутирует хромосому _c в _index

  **Форма вызова [`chromosome_mutate`](../../docs/core_catalog/bindings/audio.lm2#L11950):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_mutate(input__c input__index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  изменить bit в _index

  </details>

  **Реализация C:** [gasearch.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-271)

  Источник: [gasearch.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-270) · [liquid.h:10313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10313) · [Адаптер LMX: audio.lm2:11941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11941)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f3b1f272915e83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10314 (liquid_dsp: chromosome_mutate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10314) · [Адаптер LMX: audio.lm2:11941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11941)

- [`audio\dsp\chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5873)

  Вывести значения хромосом на экран (двоичное представление)

  **Форма вызова [`chromosome_print`](../../docs/core_catalog/bindings/audio.lm2#L5873):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_print(input__c)
  ```

  **Реализация C:** [gasearch.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-200)

  Источник: [liquid.h:10297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10297) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855) · [liquid.h:10298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10298) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e7941fccf7b6cd9e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10298 (liquid_dsp: chromosome_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10298) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

- [`audio\dsp\chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5879)

  Вывод значений хромосом на экран (представление с плавающей запятой)

  **Форма вызова [`chromosome_printf`](../../docs/core_catalog/bindings/audio.lm2#L5879):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_printf(input__c)
  ```

  **Реализация C:** [gasearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-218)

  Источник: [liquid.h:10300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10300) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855) · [liquid.h:10301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10301) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_308f5d3e6855fa8a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10301 (liquid_dsp: chromosome_printf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10301) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

- [`audio\dsp\chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5885)

  очистить хромосому (установить признаки на ноль)

  **Форма вызова [`chromosome_reset`](../../docs/core_catalog/bindings/audio.lm2#L5885):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_reset(input__c)
  ```

  **Реализация C:** [gasearch.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-229)

  Источник: [gasearch.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-228) · [liquid.h:10303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10303) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6b834b56fad854e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10304 (liquid_dsp: chromosome_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10304) · [Адаптер LMX: audio.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-5855)

- [`audio\dsp\chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L11962)

  Возвращает integer представление хромосомы

  **Форма вызова [`chromosome_value`](../../docs/core_catalog/bindings/audio.lm2#L11962):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_value(input__c input__index)
  ```

  **Реализация C:** [gasearch.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-374)

  Источник: [liquid.h:10325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10325) · [Адаптер LMX: audio.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11954) · [liquid.h:10326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10326) · [Адаптер LMX: audio.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11954)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_01c1c0dfb9fba0ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10326 (liquid_dsp: chromosome_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10326) · [Адаптер LMX: audio.lm2:11954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11954)

- [`audio\dsp\chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L11937)

  Возвращает представление хромосомы с плавающей запятой

  **Форма вызова [`chromosome_valuef`](../../docs/core_catalog/bindings/audio.lm2#L11937):**

  ```lm2
  audio\dsp\liquid_dsp\chromosome_valuef(input__c input__index)
  ```

  **Реализация C:** [gasearch.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-364)

  Источник: [liquid.h:10329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10329) · [Адаптер LMX: audio.lm2:11929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11929) · [liquid.h:10330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10330) · [Адаптер LMX: audio.lm2:11929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11929)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa01661c00d7d056).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10330 (liquid_dsp: chromosome_valuef)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10330) · [Адаптер LMX: audio.lm2:11929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-11929)

- [`audio\dsp\gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L15839)

  Создайте простой object gasearch; parameter задаются внутри _utility : служебная function приспособленности хромосомы

  **Форма вызова [`gasearch_create`](../../docs/core_catalog/bindings/audio.lm2#L15839):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_create(input__u input__userdata input__parent input__minmax)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте простой object gasearch; parameter указываются внутри _utility : служебная function приспособленности хромосомы

  </details>

  **Реализация C:** [gasearch.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-390)

  Источник: [gasearch.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-385) · [liquid.h:10339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10339) · [Адаптер LMX: audio.lm2:15826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15826)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_29352d152dae95f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10344 (liquid_dsp: gasearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10344) · [Адаптер LMX: audio.lm2:15826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15826)

- [`audio\dsp\gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L15860)

  Создайте object gasearch, указав parameter поиска.

  **Форма вызова [`gasearch_create_advanced`](../../docs/core_catalog/bindings/audio.lm2#L15860):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_create_advanced(input__utility input__userdata input__parent input__minmax input__population_size input__mutation_rate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object gasearch, указав parameter поиска.

  </details>

  **Реализация C:** [gasearch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-405)

  Источник: [gasearch.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-398) · [liquid.h:10349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10349) · [Адаптер LMX: audio.lm2:15844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15844)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e35bd3226ebf1881).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10356 (liquid_dsp: gasearch_create_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10356) · [Адаптер LMX: audio.lm2:15844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15844)

- [`audio\dsp\gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9535)

  Уничтожить object газового поиска

  **Форма вызова [`gasearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9535):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_destroy(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  уничтожить object газового поиска

  </details>

  **Реализация C:** [gasearch.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-472)

  Источник: [gasearch.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-471) · [liquid.h:10364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10364) · [Адаптер LMX: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_765cb2bf46b05db5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10365 (liquid_dsp: gasearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10365) · [Адаптер LMX: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

- [`audio\dsp\gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L9541)

  Перебрать одну эволюцию алгоритма поиска.

  **Форма вызова [`gasearch_evolve`](../../docs/core_catalog/bindings/audio.lm2#L9541):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_evolve(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  перебрать одну эволюцию алгоритма поиска

  </details>

  **Реализация C:** [gasearch.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-575)

  Источник: [gasearch.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-574) · [liquid.h:10390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10390) · [Адаптер LMX: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9ef1287f6804543f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10391 (liquid_dsp: gasearch_evolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10391) · [Адаптер LMX: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

- [`audio\dsp\gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L15778)

  Получите оптимальную хромосому

  **Форма вызова [`gasearch_getopt`](../../docs/core_catalog/bindings/audio.lm2#L15778):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_getopt(input__q input__c input__utility_opt)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить оптимальную хромосому _g: object поиска ga

  </details>

  **Реализация C:** [gasearch.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-614)

  Источник: [gasearch.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-610) · [liquid.h:10393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10393) · [Адаптер LMX: audio.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15768)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d06a34aa2f482fe2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10397 (liquid_dsp: gasearch_getopt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10397) · [Адаптер LMX: audio.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15768)

- [`audio\dsp\gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9547)

  Распечатать внутренние parameter поиска

  **Форма вызова [`gasearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9547):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  распечатать внутренние parameter поиска

  </details>

  **Реализация C:** [gasearch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-488)

  Источник: [gasearch.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-487) · [liquid.h:10367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10367) · [Адаптер LMX: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9bf159d9bad7157e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10368 (liquid_dsp: gasearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10368) · [Адаптер LMX: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

- [`audio\dsp\gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L15806)

  Выполнить поиск максимального количества итераций или целевой утилиты.

  **Форма вызова [`gasearch_run`](../../docs/core_catalog/bindings/audio.lm2#L15806):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_run(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните поиск _g : ga search object _tarutility : целевая утилита

  </details>

  **Реализация C:** [gasearch.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-558)

  Источник: [gasearch.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-554) · [liquid.h:10382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10382) · [Адаптер LMX: audio.lm2:15796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15796)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ebd265335e861eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10386 (liquid_dsp: gasearch_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10386) · [Адаптер LMX: audio.lm2:15796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15796)

- [`audio\dsp\gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L15791)

  Установить частоту мутаций для object gasearch

  **Форма вызова [`gasearch_set_mutation_rate`](../../docs/core_catalog/bindings/audio.lm2#L15791):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_set_mutation_rate(input__q input__mutation_rate)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить скорость мутации

  </details>

  **Реализация C:** [gasearch.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-544)

  Источник: [gasearch.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-543) · [liquid.h:10370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10370) · [Адаптер LMX: audio.lm2:15783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_13e6698285f35f65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10371 (liquid_dsp: gasearch_set_mutation_rate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10371) · [Адаптер LMX: audio.lm2:15783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15783)

- [`audio\dsp\gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L15821)

  Установить размер совокупности/выборки

  **Форма вызова [`gasearch_set_population_size`](../../docs/core_catalog/bindings/audio.lm2#L15821):**

  ```lm2
  audio\dsp\liquid_dsp\gasearch_set_population_size(input__q input__population_size input__selection_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить размер популяции/выборки

  </details>

  **Реализация C:** [gasearch.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-504)

  Источник: [gasearch.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgasearch.c&lang=ru#line-500) · [liquid.h:10374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10374) · [Адаптер LMX: audio.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15811)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_027dacff78d49925).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10378 (liquid_dsp: gasearch_set_population_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10378) · [Адаптер LMX: audio.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15811)

<a id="family-dsp-gradient"></a>
### Поиск по градиенту

| Аргументы | Назначение и использование |
| --- | --- |
| `_q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_v`, `_num_parameters` | Изменяемый вектор параметров поиска и его длина. |
| `_u`, `_utility`, `_userdata`, `_direction` | Функция оценки, её данные и направление поиска. |
| `_g` | Вектор вычисленного градиента. |
| `_max_iterations`, `_target_utility` | Условия остановки: число итераций и целевая оценка. |

- [`audio\dsp\gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19705)

  Создайте object поиска градиента _u: pointer служебной function

  **Форма вызова [`gradsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19705):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_create(input__userdata input__v input__num_parameters input__utility input__direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создайте object поиска градиента _u: pointer служебной function

  </details>

  **Реализация C:** [gradsearch.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-98)

  Источник: [gradsearch.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-92) · [liquid.h:10177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10177) · [Адаптер LMX: audio.lm2:19690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19690)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_718f0315d49916a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10183 (liquid_dsp: gradsearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10183) · [Адаптер LMX: audio.lm2:19690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19690)

- [`audio\dsp\gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9788)

  Уничтожить object градпоиска

  **Форма вызова [`gradsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9788):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_destroy(input__q)
  ```

  **Реализация C:** [gradsearch.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-126)

  Источник: [liquid.h:10189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10189) · [Адаптер LMX: audio.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9783) · [liquid.h:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10190) · [Адаптер LMX: audio.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d48ab9b984391b79).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10190 (liquid_dsp: gradsearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10190) · [Адаптер LMX: audio.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9783)

- [`audio\dsp\gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L16032)

  Выполнить поиск нескольких итераций, пока не будут выполнены критерии остановки.

  **Форма вызова [`gradsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L16032):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пакетное выполнение поиска градиента: выполнить множество шагов и остановиться, когда критерии будут выполнены

  </details>

  **Реализация C:** [gradsearch.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-218)

  Источник: [gradsearch.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-216) · [liquid.h:10198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10198) · [Адаптер LMX: audio.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16022)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0353b1db4778515c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10202 (liquid_dsp: gradsearch_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10202) · [Адаптер LMX: audio.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16022)

- [`audio\dsp\gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9794)

  Печатает текущий статус поиска

  **Форма вызова [`gradsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L9794):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_print(input__q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  статус печати

  </details>

  **Реализация C:** [gradsearch.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-136)

  Источник: [gradsearch.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-135) · [liquid.h:10192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10192) · [Адаптер LMX: audio.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9783)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f653b3474fc45b69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10193 (liquid_dsp: gradsearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10193) · [Адаптер LMX: audio.lm2:9783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9783)

- [`audio\dsp\gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L9779)

  Выполните итерацию одного шага, возвращая текущую утилиту.

  **Форма вызова [`gradsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L9779):**

  ```lm2
  audio\dsp\liquid_dsp\gradsearch_step(input__q)
  ```

  **Реализация C:** [gradsearch.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fgradsearch.c&lang=ru#line-163)

  Источник: [liquid.h:10195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10195) · [Адаптер LMX: audio.lm2:9773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9773) · [liquid.h:10196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10196) · [Адаптер LMX: audio.lm2:9773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9773)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_0ea29c50e10756b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10196 (liquid_dsp: gradsearch_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10196) · [Адаптер LMX: audio.lm2:9773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9773)

- [`audio\dsp\qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19686)

  Создайте простой object qnsearch; parameter указываются внутри _get_utility : pointer служебной function

  **Форма вызова [`qnsearch_create`](../../docs/core_catalog/bindings/audio.lm2#L19686):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_create(input__userdata input__v input__num_parameters input__u input__direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать object поиска method квазиньютона

  </details>

  **Реализация C:** [qnsearch.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-69)

  Источник: [qnsearch.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-68) · [liquid.h:10239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10239) · [Адаптер LMX: audio.lm2:19671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19671)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3f932a6d86775346).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10245 (liquid_dsp: qnsearch_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10245) · [Адаптер LMX: audio.lm2:19671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19671)

- [`audio\dsp\qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30082)

  Уничтожить object qnsearch

  **Форма вызова [`qnsearch_destroy`](../../docs/core_catalog/bindings/audio.lm2#L30082):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_destroy(input__g)
  ```

  **Реализация C:** [qnsearch.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-108)

  Источник: [liquid.h:10251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10251) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076) · [liquid.h:10252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10252) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7ffb76280af57f9e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10252 (liquid_dsp: qnsearch_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10252) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

- [`audio\dsp\qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L19328)

  Выполнить поиск нескольких итераций, пока не будут выполнены критерии остановки.

  **Форма вызова [`qnsearch_execute`](../../docs/core_catalog/bindings/audio.lm2#L19328):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_execute(input__q input__max_iterations input__target_utility)
  ```

  **Реализация C:** [qnsearch.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-201)

  Источник: [liquid.h:10263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10263) · [Адаптер LMX: audio.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19318) · [liquid.h:10267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10267) · [Адаптер LMX: audio.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19318)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_63282b56b529181b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10267 (liquid_dsp: qnsearch_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10267) · [Адаптер LMX: audio.lm2:19318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19318)

- [`audio\dsp\qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L30088)

  Печатает текущий статус поиска

  **Форма вызова [`qnsearch_print`](../../docs/core_catalog/bindings/audio.lm2#L30088):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_print(input__g)
  ```

  **Реализация C:** [qnsearch.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-121)

  Источник: [liquid.h:10254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10254) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076) · [liquid.h:10255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10255) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6f2d1c7838ff5316).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10255 (liquid_dsp: qnsearch_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10255) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

- [`audio\dsp\qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L30094)

  Сбрасывает внутреннее состояние

  **Форма вызова [`qnsearch_reset`](../../docs/core_catalog/bindings/audio.lm2#L30094):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_reset(input__g)
  ```

  **Реализация C:** [qnsearch.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-133)

  Источник: [liquid.h:10257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10257) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076) · [liquid.h:10258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10258) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2ff1c8464dbe6e8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10258 (liquid_dsp: qnsearch_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10258) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

- [`audio\dsp\qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L30100)

  Выполните итерацию одного шага, возвращая текущую утилиту.

  **Форма вызова [`qnsearch_step`](../../docs/core_catalog/bindings/audio.lm2#L30100):**

  ```lm2
  audio\dsp\liquid_dsp\qnsearch_step(input__g)
  ```

  <a id="worked-capi_1ebf5d099a40c097"></a>
  **Пример на LMX · `qnsearch_step`**

  Сверим ответ `qnsearch_step` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\qnsearch_step(_g)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [qnsearch.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Fqnsearch.c&lang=ru#line-149)

  Источник: [liquid.h:10260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10260) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076) · [liquid.h:10261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10261) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1ebf5d099a40c097).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10261 (liquid_dsp: qnsearch_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10261) · [Адаптер LMX: audio.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30076)

<a id="family-dsp-test-objectives"></a>
### Функции для оценки поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `_v`, `_n` | Вектор из `_n` параметров тестовой функции оценки. |
| `_userdata` | Данные, передаваемые функции оценки вызывающим алгоритмом. |

- [`audio\dsp\liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L19650)

  n-мерная мультимодальная function полезности (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_multimodal`](../../docs/core_catalog/bindings/audio.lm2#L19650):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_multimodal(input__userdata input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная мультимодальная function полезности (минимум при _v = {0,0,0...}

  </details>

  **Реализация C:** [utilities.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-81)

  Источник: [utilities.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-77) · [liquid.h:10154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10154) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a256ca722ef5a9f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10158 (liquid_dsp: liquid_multimodal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10158) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

- [`audio\dsp\liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L19658)

  n-мерная function полезности Розенброка (минимум при _v = {1,1,1...}

  **Форма вызова [`liquid_rosenbrock`](../../docs/core_catalog/bindings/audio.lm2#L19658):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_rosenbrock(input__userdata input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная function полезности Розенброка, минимум при _v = {1,1,1...}

  </details>

  **Реализация C:** [utilities.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-32)

  Источник: [utilities.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-31) · [liquid.h:10138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10138) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cf40c698549ba71e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10142 (liquid_dsp: liquid_rosenbrock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10142) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

- [`audio\dsp\liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L19666)

  n-мерная спиральная function полезности (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_spiral`](../../docs/core_catalog/bindings/audio.lm2#L19666):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_spiral(input__userdata input__v input__n)
  ```

  <a id="worked-capi_f3eeffc2015a3c50"></a>
  **Пример на LMX · `liquid_spiral`**

  Измерим отклонение результата `liquid_spiral` от опорного значения `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\liquid_spiral(_userdata _v _n)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная спиральная function полезности (минимум при _v = {0,0,0...}

  </details>

  **Реализация C:** [utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-108)

  Источник: [utilities.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-104) · [liquid.h:10162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10162) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3eeffc2015a3c50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10166 (liquid_dsp: liquid_spiral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10166) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
