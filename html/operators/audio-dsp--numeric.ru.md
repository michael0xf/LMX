# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio\dsp`.

Числовые методы вычисляют специальные функции, полиномы и вспомогательные величины для обработки сигналов. Они принимают явные аргументы; коэффициенты и пределы допустимых значений относятся к конкретной функции.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L4768) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

<a id="purpose-numeric"></a>
## Числовые и специальные функции


<a id="family-dsp-special"></a>
### Специальные функции

| Аргументы | Назначение и использование |
| --- | --- |
| `_z`, `_alpha`, `_beta`, `_nu`, `_n` | Аргумент и параметры порядка специальных функций: Gamma, Bessel и связанных функций. |
| `_q`, `q` | Объект обработки с текущими настройками и историей; `copy` получает исходный объект, `reset` сбрасывает его состояние. |
| `_level`, `_callback`, `_context`, `_config`, `_fid` | Настройки журнала: порог сообщений, callback с пользовательскими данными, конфигурация или выходной поток. |
| `_i`, `_wlen` | Индекс и длина окна для вспомогательных оконных функций. |

- [`audio\dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8695)

  log Модифицированная function Бесселя первого рода

  **Форма вызова [`liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8695):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnbesselif(input__nu input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  log(I_v(z)) : log Модифицированная function Бесселя первого рода

  </details>

  **Реализация C:** [math.bessel.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-42)

  Источник: [math.bessel.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-40) · [liquid.h:7827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7827) · [Адаптер LMX: audio.lm2:8673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7366c55eda5af87c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7828 (liquid_dsp: liquid_lnbesselif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7828) · [Адаптер LMX: audio.lm2:8673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8673)

- [`audio\dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8688)

  function Бесселя первого рода

  **Форма вызова [`liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8688):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseljf(input__nu input__z)
  ```

  **Реализация C:** [math.bessel.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-124)

  Источник: [math.bessel.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-122) · [liquid.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7836) · [Адаптер LMX: audio.lm2:8673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a92a735acc89eea7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7837 (liquid_dsp: liquid_besseljf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7837) · [Адаптер LMX: audio.lm2:8673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8673)

- [`audio\dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L9035)

  function Бесселя первого рода (нулевого порядка)

  **Форма вызова [`liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L9035):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselj0f(input__z)
  ```

  **Реализация C:** [math.bessel.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-170)

  Источник: [math.bessel.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-168) · [liquid.h:7839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7839) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da908e6db2bc586e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7840 (liquid_dsp: liquid_besselj0f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7840) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

- [`audio\dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8681)

  Модифицированная function Бесселя первого рода.

  **Форма вызова [`liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8681):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besselif(input__nu input__z)
  ```

  **Реализация C:** [math.bessel.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-94)

  Источник: [math.bessel.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-93) · [liquid.h:7830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7830) · [Адаптер LMX: audio.lm2:8673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8673)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e9fbb5bda1c8fc6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7831 (liquid_dsp: liquid_besselif)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7831) · [Адаптер LMX: audio.lm2:8673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8673)

- [`audio\dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L9029)

  Модифицированная function Бесселя первого рода (нулевого порядка)

  **Форма вызова [`liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L9029):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_besseli0f(input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  I_0(z): Модифицированная function Бесселя первого рода (нулевой порядок).

  </details>

  **Реализация C:** [math.bessel.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-117)

  Источник: [math.bessel.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-116) · [liquid.h:7833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7833) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94f3d58dbc1a8d14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7834 (liquid_dsp: liquid_besseli0f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7834) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

- [`audio\dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L8548)

  Q-function Маркума (M=1)

  **Форма вызова [`liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L8548):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQ1f(input__alpha input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Q-function Маркума (M=1)
  TODO : , проверьте это вычисление [Helstrom:1960], [Proakis:2001]

  </details>

  **Реализация C:** [math.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-87)

  Источник: [math.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-83) · [liquid.h:7851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7851) · [Адаптер LMX: audio.lm2:8540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8540)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb809efabb8a2181).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7852 (liquid_dsp: liquid_MarcumQ1f)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7852) · [Адаптер LMX: audio.lm2:8540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8540)

- [`audio\dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L16879)

  Q-function Маркума

  **Форма вызова [`liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L16879):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_MarcumQf(input__M input__alpha input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Q-function Marcum TODO : проверьте это вычисление [Helstrom:1960], [Proakis:2001], [Helstrom:1992]

  </details>

  **Реализация C:** [math.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-55)

  Источник: [math.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-51) · [liquid.h:7846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7846) · [Адаптер LMX: audio.lm2:16869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16869)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f3e410cce269081).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7847 (liquid_dsp: liquid_MarcumQf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7847) · [Адаптер LMX: audio.lm2:16869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16869)

- [`audio\dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L9023)

  Q-function

  **Форма вызова [`liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L9023):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_Qf(input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  infty Q(z) = 1/sqrt(2 pi) int { exp(-u^2/2) du } z

  Q(z) = (1/2)*(1 - erf(z/sqrt(2)))

  </details>

  **Реализация C:** [math.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-46)

  Источник: [math.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-41) · [liquid.h:7843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7843) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6032ae63b353e2cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7844 (liquid_dsp: liquid_Qf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7844) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

- [`audio\dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L9041)

  Гамма(z)

  **Форма вызова [`liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L9041):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gammaf(input__z)
  ```

  **Реализация C:** [math.gamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-74)

  Источник: [liquid.h:7807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7807) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017) · [liquid.h:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7808) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_658da9d4e126f5d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7808 (liquid_dsp: liquid_gammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7808) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

- [`audio\dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L19642)

  n-мерная обратная function полезности Гаусса (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L19642):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_invgauss(input__userdata input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная обратная function полезности Гаусса (минимум при _v = {1,1,1...}

  </details>

  **Реализация C:** [utilities.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-55)

  Источник: [utilities.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-51) · [liquid.h:10146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10146) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bda28eaafb09468e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10150 (liquid_dsp: liquid_invgauss)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10150) · [Адаптер LMX: audio.lm2:19632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19632)

- [`audio\dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L9047)

  MODULE : математика

  **Форма вызова [`liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L9047):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lngammaf(input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ln( Гамма(z) )

  гамма-function

  liquid_lngammaf() : log( Gamma(z) ) liquid_gammaf() : Gamma(z) liquid_lnlowergammaf() : log( gamma(z,a) ), нижняя неполная liquid_lnuppergammaf() : log( Gamma(z,a) ), верхняя неполная liquid_lowergammaf() : gamma(z,a), нижнее неполное liquid_uppergammaf() : Gamma(z,a), верхнее неполное liquid_factorialf() : z!

  </details>

  **Реализация C:** [math.gamma.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-43)

  Источник: [math.gamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-23) · [liquid.h:7800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7800) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_126a499af3c84399).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7805 (liquid_dsp: liquid_lngammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7805) · [Адаптер LMX: audio.lm2:9017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9017)

- [`audio\dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9060)

  нижняя неполная гамма-function

  **Форма вызова [`liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9060):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnlowergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-96)

  Источник: [math.gamma.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-93) · [liquid.h:7810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7810) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5398e66ac671db7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7811 (liquid_dsp: liquid_lnlowergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7811) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

- [`audio\dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9068)

  верхняя неполная гамма-function

  **Форма вызова [`liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9068):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lnuppergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-136)

  Источник: [math.gamma.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-135) · [liquid.h:7813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7813) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3f30b7f30f24d4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7814 (liquid_dsp: liquid_lnuppergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7814) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

- [`audio\dsp\liquid_log`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b)

  добавить сообщение журнала в регистратор

  **Форма вызова `liquid_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C — варианты исходников:** [logging.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-621) · [logging.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-767)

  Источник: [liquid.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-498) · [Описание LMX: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1692) · [liquid.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-504) · [Описание LMX: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1692)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_028aff9a92fc9a9b).

  **По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:504 (liquid_dsp: liquid_log)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-504) · [Описание LMX: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1692)

- [`audio\dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L17912)

  добавить callback с context

  **Форма вызова [`liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L17912):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_callback(input__q input__callback input__context input__level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить callback с context

  </details>

  **Реализация C — варианты исходников:** [logging.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-461) · [logging.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-732)

  Источник: [logging.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-731) · [liquid.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-431) · [Адаптер LMX: audio.lm2:17900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17900)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd0c12c009d1cd5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:436 (liquid_dsp: liquid_logger_add_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-436) · [Адаптер LMX: audio.lm2:17900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17900)

- [`audio\dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L17940)

  добавить pointer файла, для которого будут добавляться журналы; используйте :api:`liquid_logger_close_file`, чтобы прекратить добавление в файл

  **Форма вызова [`liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L17940):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_file(input__q input__fid input__level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить pointer файла, для которого будут добавляться журналы; когда файл закрыт, callback

  </details>

  **Реализация C — варианты исходников:** [logging.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-488) · [logging.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-739)

  Источник: [logging.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-738) · [liquid.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-441) · [Адаптер LMX: audio.lm2:17930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17930)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38d0f7fd4dd6071a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:446 (liquid_dsp: liquid_logger_add_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-446) · [Адаптер LMX: audio.lm2:17930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17930)

- [`audio\dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L17833)

  открыть файл для добавления логов, вернув pointer на file handle (или NULL в случае ошибки); используйте :api:`liquid_logger_close_file`, чтобы прекратить добавление к файлу _fid : file handle _return : pointer FILE, если файл был успешно открыт для записи, в противном случае NULL

  **Форма вызова [`liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L17833):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_add_filename(input__q input__filename input__level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  открыть файл для добавления логов, вернув pointer на file handle (или NULL в случае ошибки); когда файл закрыт, callback перестанет добавляться в файл

  </details>

  **Реализация C — варианты исходников:** [logging.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-496) · [logging.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-746)

  Источник: [logging.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-744) · [liquid.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-450) · [Адаптер LMX: audio.lm2:17821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17821)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fba2cd031025364d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:456 (liquid_dsp: liquid_logger_add_filename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-456) · [Адаптер LMX: audio.lm2:17821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17821)

- [`audio\dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L17925)

  закрыть файл и удалить из списка callback

  **Форма вызова [`liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L17925):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_close_file(input__q input__fid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  закрыть файл и удалить из списка callback

  </details>

  **Реализация C — варианты исходников:** [logging.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-512) · [logging.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-755)

  Источник: [logging.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-511) · [liquid.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-460) · [Адаптер LMX: audio.lm2:17917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17917)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fdc47baacf678fe3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:463 (liquid_dsp: liquid_logger_close_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-463) · [Адаптер LMX: audio.lm2:17917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17917)

- [`audio\dsp\liquid_logger_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6)

  создать object журнала с parameter по умолчанию

  **Форма вызова `liquid_logger_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C — варианты исходников:** [logging.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-286) · [logging.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-699)

  Источник: [liquid.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-394) · [Описание LMX: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1704) · [liquid.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-395) · [Описание LMX: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1704)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_32a3f9c0da9f80a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:395 (liquid_dsp: liquid_logger_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-395) · [Описание LMX: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1704)

- [`audio\dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10633)

  уничтожить object регистратора, освободив всю внутреннюю memory

  **Форма вызова [`liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L10633):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_destroy(input__q)
  ```

  **Реализация C — варианты исходников:** [logging.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-293) · [logging.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-706)

  Источник: [logging.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-705) · [liquid.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-397) · [Адаптер LMX: audio.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10627)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f229153547284a0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:398 (liquid_dsp: liquid_logger_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-398) · [Адаптер LMX: audio.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10627)

- [`audio\dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L10655)

  получить конфигурацию вывода

  **Форма вызова [`liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L10655):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_config(input_q)
  ```

  **Реализация C:** [logging.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-365)

  Источник: [logging.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-364) · [liquid.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-415) · [Адаптер LMX: audio.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_125a2bb08e851ddc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:416 (liquid_dsp: liquid_logger_get_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-416) · [Адаптер LMX: audio.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10649)

- [`audio\dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L10661)

  получить уровень регистрации для основного дисплея

  **Форма вызова [`liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L10661):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_level(input_q)
  ```

  **Реализация C:** [logging.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-349)

  Источник: [liquid.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-409) · [Адаптер LMX: audio.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10649) · [liquid.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-410) · [Адаптер LMX: audio.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10649)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f7a2691415b5a88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:410 (liquid_dsp: liquid_logger_get_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-410) · [Адаптер LMX: audio.lm2:10649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10649)

- [`audio\dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L10671)

  получить количество используемых в данный момент callback. _return: количество используемых в данный момент callback.

  **Форма вызова [`liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L10671):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_callbacks(input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить количество callback, используемых в настоящее время

  </details>

  **Реализация C — варианты исходников:** [logging.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-571) · [logging.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-760)

  Источник: [logging.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-759) · [liquid.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-466) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_847ba0c6da7ad4fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:468 (liquid_dsp: liquid_logger_get_num_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-468) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L10677)

  получить количество зарегистрированных событий "debug". _return: количество зарегистрированных событий "debug".

  **Форма вызова [`liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L10677):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_debug(input_q)
  ```

  **Реализация C:** [logging.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-596)

  Источник: [liquid.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-478) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ecedc556b816912a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:480 (liquid_dsp: liquid_logger_get_num_debug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-480) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L10683)

  получить количество зарегистрированных событий "error". _return: количество зарегистрированных событий "error".

  **Форма вызова [`liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L10683):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_error(input_q)
  ```

  **Реализация C:** [logging.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-611)

  Источник: [liquid.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-490) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-492) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b0defe42f87a078).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:492 (liquid_dsp: liquid_logger_get_num_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-492) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L10689)

  получить общее количество событий журнала. _return: общее количество событий журнала.

  **Форма вызова [`liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L10689):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_events(input_q)
  ```

  **Реализация C:** [logging.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-583)

  Источник: [liquid.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-470) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-472) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6974ef998c9d0b09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:472 (liquid_dsp: liquid_logger_get_num_events)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-472) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L10695)

  получить количество зарегистрированных событий "fatal". _return: количество зарегистрированных событий "fatal".

  **Форма вызова [`liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L10695):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_fatal(input_q)
  ```

  **Реализация C:** [logging.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-616)

  Источник: [liquid.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-494) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-496) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_249661479478034b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:496 (liquid_dsp: liquid_logger_get_num_fatal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-496) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L10701)

  получить количество зарегистрированных событий "info". _return: количество зарегистрированных событий "info".

  **Форма вызова [`liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L10701):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_info(input_q)
  ```

  **Реализация C:** [logging.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-601)

  Источник: [liquid.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-482) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-484) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a829a7ad4a11e996).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:484 (liquid_dsp: liquid_logger_get_num_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-484) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L10707)

  получить количество зарегистрированных событий "trace". _return: количество зарегистрированных событий "trace".

  **Форма вызова [`liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L10707):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_trace(input_q)
  ```

  **Реализация C:** [logging.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-591)

  Источник: [liquid.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-474) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-476) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f38fcd6afdb1aba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:476 (liquid_dsp: liquid_logger_get_num_trace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-476) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L10713)

  получить количество зарегистрированных событий "warning". _return: количество зарегистрированных событий "warning".

  **Форма вызова [`liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L10713):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_get_num_warn(input_q)
  ```

  **Реализация C:** [logging.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-606)

  Источник: [liquid.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-486) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665) · [liquid.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-488) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07a649b84593c87e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:488 (liquid_dsp: liquid_logger_get_num_warn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-488) · [Адаптер LMX: audio.lm2:10665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10665)

- [`audio\dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L10639)

  вывести информацию о регистраторе на стандартный вывод

  **Форма вызова [`liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L10639):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_print(input__q)
  ```

  **Реализация C — варианты исходников:** [logging.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-318) · [logging.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-714)

  Источник: [logging.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-713) · [liquid.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-403) · [Адаптер LMX: audio.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10627)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98062ca87ea320db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:404 (liquid_dsp: liquid_logger_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-404) · [Адаптер LMX: audio.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10627)

- [`audio\dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L10645)

  сброс внутренних счетчиков object регистратора, уровень сброса, очистка callback

  **Форма вызова [`liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L10645):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_reset(input__q)
  ```

  **Реализация C — варианты исходников:** [logging.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-299) · [logging.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-710)

  Источник: [logging.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-709) · [liquid.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-400) · [Адаптер LMX: audio.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10627)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3a2c271af32cd27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:401 (liquid_dsp: liquid_logger_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-401) · [Адаптер LMX: audio.lm2:10627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-10627)

- [`audio\dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L17847)

  установить конфигурацию выходного дисплея

  **Форма вызова [`liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L17847):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config(input_q input__config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить конфигурацию вывода

  </details>

  **Реализация C — варианты исходников:** [logging.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-356) · [logging.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-722)

  Источник: [logging.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-355) · [liquid.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-412) · [Адаптер LMX: audio.lm2:17838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17838)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c897ab084f60e18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:413 (liquid_dsp: liquid_logger_set_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-413) · [Адаптер LMX: audio.lm2:17838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17838)

- [`audio\dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L17816)

  Настройте object журналирования на основе строки. Это устанавливает как отображение вывода, так и уровень, позволяющий легко анализировать командную строку.

  **Форма вызова [`liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L17816):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_config_str(input_q input__config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  настроить object на основе форматирования string

  </details>

  **Реализация C:** [logging.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-372)

  Источник: [logging.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-371) · [liquid.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-418) · [Адаптер LMX: audio.lm2:17806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17806)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f02f4f86cb41ea9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:421 (liquid_dsp: liquid_logger_set_config_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-421) · [Адаптер LMX: audio.lm2:17806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17806)

- [`audio\dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L17859)

  установить уровень журнала; любое значение ниже этого не будет зарегистрировано

  **Форма вызова [`liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L17859):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_level(input_q input__level)
  ```

  **Реализация C — варианты исходников:** [logging.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-335) · [logging.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-718)

  Источник: [logging.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-717) · [liquid.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-406) · [Адаптер LMX: audio.lm2:17851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17851)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6743c215415dce50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:407 (liquid_dsp: liquid_logger_set_level)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-407) · [Адаптер LMX: audio.lm2:17851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17851)

- [`audio\dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L17895)

  добавить function lock с context

  **Форма вызова [`liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L17895):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_logger_set_lock(input__q input__callback input__context)
  ```

  **Реализация C — варианты исходников:** [logging.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-451) · [logging.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-726)

  Источник: [liquid.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-423) · [Адаптер LMX: audio.lm2:17885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17885) · [liquid.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-427) · [Адаптер LMX: audio.lm2:17885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17885)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfae10e75f76c60d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:427 (liquid_dsp: liquid_logger_set_lock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-427) · [Адаптер LMX: audio.lm2:17885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-17885)

- [`audio\dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9076)

  нижняя неполная гамма-function

  **Форма вызова [`liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9076):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_lowergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-143)

  Источник: [math.gamma.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-142) · [liquid.h:7816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7816) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4989803c910f167).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7817 (liquid_dsp: liquid_lowergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7817) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

- [`audio\dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L32811)

  Треугольное окно

  **Форма вызова [`liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L32811):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_triangular(input__i input__wlen input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Треугольное окно

  </details>

  **Реализация C:** [windows.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-326)

  Источник: [windows.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-325) · [liquid.h:7943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7943) · [Адаптер LMX: audio.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32801)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e114ae788987a8b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7947 (liquid_dsp: liquid_triangular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7947) · [Адаптер LMX: audio.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32801)

- [`audio\dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9084)

  верхняя неполная гамма-function

  **Форма вызова [`liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L9084):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_uppergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-149)

  Источник: [math.gamma.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-148) · [liquid.h:7819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7819) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fec19d525eeb5749).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7820 (liquid_dsp: liquid_uppergammaf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7820) · [Адаптер LMX: audio.lm2:9051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9051)

- [`audio\dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L8834)

  грех(пи х) / (пи х)

  **Форма вызова [`sincf`](../../docs/core_catalog/bindings/audio.lm2#L8834):**

  ```lm2
  audio\dsp\liquid_dsp\sincf(input__x)
  ```

  <a id="worked-capi_460fee59c444a0ba"></a>
  **Пример на LMX · `sincf`**

  Измерим отклонение результата `sincf` от опорного значения `reference`.

  ```lm2
  float: observed := audio\dsp\liquid_dsp\sincf(_x)
  float: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить sinc(x) = sin(pi*x) / (pi*x)

  </details>

  **Реализация C:** [math.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-127)

  Источник: [math.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-126) · [liquid.h:7855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7855) · [Адаптер LMX: audio.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8816)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_460fee59c444a0ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7856 (liquid_dsp: sincf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7856) · [Адаптер LMX: audio.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8816)

- [`audio\dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L32818)

  **Форма вызова [`triangular`](../../docs/core_catalog/bindings/audio.lm2#L32818):**

  ```lm2
  audio\dsp\liquid_dsp\triangular(input__i input__wlen input__n)
  ```

  **Реализация C:** [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-392)

  Источник: [liquid.h:7982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7982) · [Адаптер LMX: audio.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32801) · [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07c890a0dfb9ccd0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7982 (liquid_dsp: triangular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7982) · [Адаптер LMX: audio.lm2:32801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32801)

<a id="family-dsp-phase"></a>
### Фаза, масштаб и единицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_theta`, `_n` | Массив из `_n` фаз в радианах; `unwrap` изменяет его на месте, устраняя скачки на 2π. |
| `_v`, `_val`, `_unit`, `_scale` | Число для представления с масштабным множителем; `_unit`/`_scale` получают выбранную единицу и масштаб. |

- [`audio\dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L30545)

  преобразовать необработанное значение в величину в метрическом масштабе и вернуть префикс единицы измерения, например: 0.01397 -> 13.97 с единицей измерения 'm'

  **Форма вызова [`liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L30545):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_convert_units(input__v)
  ```

  <a id="worked-capi_915e5fd82b4d51c5"></a>
  **Пример на LMX · `liquid_convert_units`**

  Соберём входные данные для `liquid_convert_units` в одном описании метода.

  ```lm2
  ReadLiquidConvertUnits:
      @float: _v
      return: char
      run:
          return: audio\dsp\liquid_dsp\liquid_convert_units(_v)
  ```

  При вызове `run` получим значение типа `char`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать необработанное значение в величину в метрическом масштабе и вернуть префикс единицы измерения
  пример: 0.01397 -> 13.97  с блоком 'm'

  </details>

  **Реализация C:** [utility.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-60)

  Источник: [utility.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-58) · [liquid.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11001) · [Адаптер LMX: audio.lm2:30538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30538)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_915e5fd82b4d51c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:11003 (liquid_dsp: liquid_convert_units)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11003) · [Адаптер LMX: audio.lm2:30538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30538)

- [`audio\dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15308)

  получить масштаб для константы, особенно для целей построения графиков

  **Форма вызова [`liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L15308):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_get_scale(input__val input__unit input__scale)
  ```

  **Реализация C:** [utility.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-40)

  Источник: [utility.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-36) · [liquid.h:10993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10993) · [Адаптер LMX: audio.lm2:15298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15298)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0ea7408261cf456).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10997 (liquid_dsp: liquid_get_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10997) · [Адаптер LMX: audio.lm2:15298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15298)

- [`audio\dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L20717)

  НКО коммунальные услуги

  **Форма вызова [`liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L20717):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase(input__theta input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  фаза разворачивания array (базовая)

  фаза разворачивания array (базовая)

  </details>

  **Реализация C:** [nco.utilities.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-38)

  Источник: [nco.utilities.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-37) · [liquid.h:10022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10022) · [Адаптер LMX: audio.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20710)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa32ce0658e16203).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10025 (liquid_dsp: liquid_unwrap_phase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10025) · [Адаптер LMX: audio.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20710)

- [`audio\dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L20724)

  этап развертывания array (расширенный)

  **Форма вызова [`liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L20724):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unwrap_phase2(input__theta input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  фаза развертывания array (дополнительно) TODO: проверьте этот method

  </details>

  **Реализация C:** [nco.utilities.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-50)

  Источник: [nco.utilities.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-48) · [liquid.h:10027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10027) · [Адаптер LMX: audio.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20710)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff73819188aed6a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:10028 (liquid_dsp: liquid_unwrap_phase2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10028) · [Адаптер LMX: audio.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-20710)

<a id="family-dsp-integer"></a>
### Целочисленные вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Целые аргументы факторизации, модульной степени, проверки простоты или битовой операции. |
| `_factors`, `_num_factors` | Массив найденных множителей и место для их количества. |

- [`audio\dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27183)

  вычислить простые множители числа

  **Форма вызова [`liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L27183):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить простые множители числа

  </details>

  **Реализация C:** [modular_arithmetic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-55)

  Источник: [modular_arithmetic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-51) · [liquid.h:8192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8192) · [Адаптер LMX: audio.lm2:27173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cddd8eb24e4207c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8196 (liquid_dsp: liquid_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8196) · [Адаптер LMX: audio.lm2:27173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27173)

- [`audio\dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L33244)

  н!

  **Форма вызова [`liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L33244):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_factorialf(input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить _n!

  </details>

  **Реализация C:** [math.gamma.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-155)

  Источник: [math.gamma.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-154) · [liquid.h:7822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7822) · [Адаптер LMX: audio.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33238)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e4b56cb9479d02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7823 (liquid_dsp: liquid_factorialf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7823) · [Адаптер LMX: audio.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33238)

- [`audio\dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L33488)

  вычислить наибольший общий делитель между integer \(p\) и \(q\)

  **Форма вызова [`liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L33488):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_gcd(input__p input__q)
  ```

  **Реализация C:** [modular_arithmetic.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-116)

  Источник: [modular_arithmetic.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-115) · [liquid.h:8208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8208) · [Адаптер LMX: audio.lm2:33480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33480)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0e85fa013befd5a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8209 (liquid_dsp: liquid_gcd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8209) · [Адаптер LMX: audio.lm2:33480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33480)

- [`audio\dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L33264)

  число простое?

  **Форма вызова [`liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L33264):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_is_prime(input__n)
  ```

  <a id="worked-capi_a5f1c9643ff35e5f"></a>
  **Пример на LMX · `liquid_is_prime`**

  Проверим число 17 на простоту.

  ```lm2
  uint: candidate := 17
  int: prime := audio\dsp\liquid_dsp\liquid_is_prime(candidate)
  ```

  У 17 всего два положительных делителя, 1 и 17.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определить, является ли число простым (медленный, простой method) https://en.ikipedia.org/wiki/Primality_test#Pseudocode (спасибо К. Розенбергу за подсказку)

  </details>

  **Реализация C:** [modular_arithmetic.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-34)

  Источник: [modular_arithmetic.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-31) · [liquid.h:8189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8189) · [Адаптер LMX: audio.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33258)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f1c9643ff35e5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8190 (liquid_dsp: liquid_is_prime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8190) · [Адаптер LMX: audio.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33258)

- [`audio\dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L32721)

  вычислить c = base^exp (модуль n)

  **Форма вызова [`liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L32721):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_modpow(input__base input__exp input__n)
  ```

  **Реализация C:** [modular_arithmetic.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-147)

  Источник: [modular_arithmetic.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-146) · [liquid.h:8212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8212) · [Адаптер LMX: audio.lm2:32711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32711)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d915f05bf47dfe11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8213 (liquid_dsp: liquid_modpow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8213) · [Адаптер LMX: audio.lm2:32711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-32711)

- [`audio\dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L33191)

  (n выберите k) = n! / (к! (н-к)!)

  **Форма вызова [`liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L33191):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nchoosek(input__n input__k)
  ```

  **Реализация C:** [math.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-159)

  Источник: [math.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-158) · [liquid.h:7861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7861) · [Адаптер LMX: audio.lm2:33183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33183)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3565e3717a48edd3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7862 (liquid_dsp: liquid_nchoosek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7862) · [Адаптер LMX: audio.lm2:33183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33183)

- [`audio\dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L33617)

  следующая степень 2 : y = ceil(log2(_x))

  **Форма вызова [`liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L33617):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_nextpow2(input__x)
  ```

  **Реализация C:** [math.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-142)

  Источник: [math.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-141) · [liquid.h:7858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7858) · [Адаптер LMX: audio.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33586)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e5c14ec04c7a52).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:7859 (liquid_dsp: liquid_nextpow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7859) · [Адаптер LMX: audio.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33586)

- [`audio\dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L33167)

  найти наименьший примитивный корень из _n

  **Форма вызова [`liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L33167):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root(input__n)
  ```

  **Реализация C:** [modular_arithmetic.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-160)

  Источник: [modular_arithmetic.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-159) · [liquid.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8217) · [Адаптер LMX: audio.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33161)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5dfefec3fae9ef3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8218 (liquid_dsp: liquid_primitive_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8218) · [Адаптер LMX: audio.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33161)

- [`audio\dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L33173)

  найти наименьший примитивный корень из _n, предполагая, что _n — простое число

  **Форма вызова [`liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L33173):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_primitive_root_prime(input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  найти наименьший примитивный корень из _n (при условии, что _n — простое число)

  </details>

  **Реализация C:** [modular_arithmetic.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-167)

  Источник: [modular_arithmetic.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-166) · [liquid.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8220) · [Адаптер LMX: audio.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33161)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24ed94b6a4e1b95c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8221 (liquid_dsp: liquid_primitive_root_prime)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8221) · [Адаптер LMX: audio.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33161)

- [`audio\dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L33179)

  function Эйлера

  **Форма вызова [`liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L33179):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_totient(input__n)
  ```

  **Реализация C:** [modular_arithmetic.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-225)

  Источник: [modular_arithmetic.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-224) · [liquid.h:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8223) · [Адаптер LMX: audio.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33161)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa8317deb66ea162).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8224 (liquid_dsp: liquid_totient)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8224) · [Адаптер LMX: audio.lm2:33161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-33161)

- [`audio\dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27191)

  вычислить уникальные простые множители числа

  **Форма вызова [`liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L27191):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_unique_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить уникальные простые множители числа

  </details>

  **Реализация C:** [modular_arithmetic.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-84)

  Источник: [modular_arithmetic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-80) · [liquid.h:8200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8200) · [Адаптер LMX: audio.lm2:27173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27173)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df25ac6d1b21dc00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Цифровая обработка сигналов](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%B1%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%BA%D0%B0_%D1%81%D0%B8%D0%B3%D0%BD%D0%B0%D0%BB%D0%BE%D0%B2) · [Исходник C: liquid.h:8204 (liquid_dsp: liquid_unique_factor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8204) · [Адаптер LMX: audio.lm2:27173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-27173)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
