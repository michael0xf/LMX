# Числовые и специальные функции

Числовые и специальные функции — библиотека liquid-dsp.

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `audio.dsp`.

Числовые методы вычисляют специальные функции, полиномы и вспомогательные величины для обработки сигналов. Они принимают явные аргументы; коэффициенты и пределы допустимых значений относятся к конкретной функции.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| liquid-dsp | [Справка](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4719) | Потоковые фильтры, модуляция, ресемплинг и базовые операции DSP. |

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

- [`audio.dsp\liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8092)

  log Модифицированная function Бесселя первого рода

  **Форма вызова [`liquid_lnbesselif`](../../docs/core_catalog/bindings/audio.lm2#L8092):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lnbesselif(input__nu input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  log(I_v(z)) : log Модифицированная function Бесселя первого рода

  </details>

  **Реализация C:** [math.bessel.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-42)

  Источник: [math.bessel.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-40) · [liquid.h:7827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7827) · [LMX adapter: audio.lm2:8071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7366c55eda5af87c).

  <a id="reading-method-capi_7366c55eda5af87c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8085)

  function Бесселя первого рода

  **Форма вызова [`liquid_besseljf`](../../docs/core_catalog/bindings/audio.lm2#L8085):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besseljf(input__nu input__z)
  ```

  **Реализация C:** [math.bessel.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-124)

  Источник: [math.bessel.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-122) · [liquid.h:7836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7836) · [LMX adapter: audio.lm2:8071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a92a735acc89eea7).

  <a id="reading-method-capi_a92a735acc89eea7"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L8408)

  function Бесселя первого рода (нулевого порядка)

  **Форма вызова [`liquid_besselj0f`](../../docs/core_catalog/bindings/audio.lm2#L8408):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besselj0f(input__z)
  ```

  **Реализация C:** [math.bessel.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-170)

  Источник: [math.bessel.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-168) · [liquid.h:7839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7839) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_da908e6db2bc586e).

  <a id="reading-method-capi_da908e6db2bc586e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8078)

  Модифицированная function Бесселя первого рода.

  **Форма вызова [`liquid_besselif`](../../docs/core_catalog/bindings/audio.lm2#L8078):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besselif(input__nu input__z)
  ```

  **Реализация C:** [math.bessel.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-94)

  Источник: [math.bessel.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-93) · [liquid.h:7830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7830) · [LMX adapter: audio.lm2:8071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8071)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1e9fbb5bda1c8fc6).

  <a id="reading-method-capi_1e9fbb5bda1c8fc6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L8402)

  Модифицированная function Бесселя первого рода (нулевого порядка)

  **Форма вызова [`liquid_besseli0f`](../../docs/core_catalog/bindings/audio.lm2#L8402):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_besseli0f(input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  I_0(z): Модифицированная function Бесселя первого рода (нулевой порядок).

  </details>

  **Реализация C:** [math.bessel.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-117)

  Источник: [math.bessel.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.bessel.c&lang=ru#line-116) · [liquid.h:7833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7833) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_94f3d58dbc1a8d14).

  <a id="reading-method-capi_94f3d58dbc1a8d14"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L7950)

  Q-function Маркума (M=1)

  **Форма вызова [`liquid_MarcumQ1f`](../../docs/core_catalog/bindings/audio.lm2#L7950):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_MarcumQ1f(input__alpha input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Q-function Маркума (M=1)
  TODO : , проверьте это вычисление [Helstrom:1960], [Proakis:2001]

  </details>

  **Реализация C:** [math.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-87)

  Источник: [math.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-83) · [liquid.h:7851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7851) · [LMX adapter: audio.lm2:7943](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-7943)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cb809efabb8a2181).

  <a id="reading-method-capi_cb809efabb8a2181"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L15652)

  Q-function Маркума

  **Форма вызова [`liquid_MarcumQf`](../../docs/core_catalog/bindings/audio.lm2#L15652):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_MarcumQf(input__M input__alpha input__beta)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Q-function Marcum TODO : проверьте это вычисление [Helstrom:1960], [Proakis:2001], [Helstrom:1992]

  </details>

  **Реализация C:** [math.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-55)

  Источник: [math.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-51) · [liquid.h:7846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7846) · [LMX adapter: audio.lm2:15643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-15643)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_1f3e410cce269081).

  <a id="reading-method-capi_1f3e410cce269081"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L8396)

  Q-function

  **Форма вызова [`liquid_Qf`](../../docs/core_catalog/bindings/audio.lm2#L8396):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_Qf(input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  infty Q(z) = 1/sqrt(2 pi) int { exp(-u^2/2) du } z

  Q(z) = (1/2)*(1 - erf(z/sqrt(2)))

  </details>

  **Реализация C:** [math.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-46)

  Источник: [math.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-41) · [liquid.h:7843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7843) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6032ae63b353e2cf).

  <a id="reading-method-capi_6032ae63b353e2cf"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L8414)

  Гамма(z)

  **Форма вызова [`liquid_gammaf`](../../docs/core_catalog/bindings/audio.lm2#L8414):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_gammaf(input__z)
  ```

  **Реализация C:** [math.gamma.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-74)

  Источник: [liquid.h:7807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7807) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8390) · [liquid.h:7808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7808) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_658da9d4e126f5d0).

  <a id="reading-method-capi_658da9d4e126f5d0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L18309)

  n-мерная обратная function полезности Гаусса (минимум при _v = {0,0,0...}

  **Форма вызова [`liquid_invgauss`](../../docs/core_catalog/bindings/audio.lm2#L18309):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_invgauss(input__userdata input__v input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  n-мерная обратная function полезности Гаусса (минимум при _v = {1,1,1...}

  </details>

  **Реализация C:** [utilities.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-55)

  Источник: [utilities.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Foptim%2Fsrc%2Futilities.c&lang=ru#line-51) · [liquid.h:10146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10146) · [LMX adapter: audio.lm2:18299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-18299)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_bda28eaafb09468e).

  <a id="reading-method-capi_bda28eaafb09468e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L8420)

  MODULE : математика

  **Форма вызова [`liquid_lngammaf`](../../docs/core_catalog/bindings/audio.lm2#L8420):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lngammaf(input__z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ln( Гамма(z) )

  гамма-function

  liquid_lngammaf() : log( Gamma(z) ) liquid_gammaf() : Gamma(z) liquid_lnlowergammaf() : log( gamma(z,a) ), нижняя неполная liquid_lnuppergammaf() : log( Gamma(z,a) ), верхняя неполная liquid_lowergammaf() : gamma(z,a), нижнее неполное liquid_uppergammaf() : Gamma(z,a), верхнее неполное liquid_factorialf() : z!

  </details>

  **Реализация C:** [math.gamma.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-43)

  Источник: [math.gamma.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-23) · [liquid.h:7800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7800) · [LMX adapter: audio.lm2:8390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8390)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_126a499af3c84399).

  <a id="reading-method-capi_126a499af3c84399"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8432)

  нижняя неполная гамма-function

  **Форма вызова [`liquid_lnlowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8432):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lnlowergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-96)

  Источник: [math.gamma.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-93) · [liquid.h:7810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7810) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5398e66ac671db7b).

  <a id="reading-method-capi_5398e66ac671db7b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8440)

  верхняя неполная гамма-function

  **Форма вызова [`liquid_lnuppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8440):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lnuppergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-136)

  Источник: [math.gamma.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-135) · [liquid.h:7813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7813) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f3f30b7f30f24d4e).

  <a id="reading-method-capi_f3f30b7f30f24d4e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_log`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_028aff9a92fc9a9b)

  добавить сообщение журнала в регистратор

  **Форма вызова `liquid_log`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C — варианты исходников:** [logging.c:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-621) · [logging.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-767)

  Источник: [liquid.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-498) · [Описание LMX: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1692) · [liquid.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-504) · [Описание LMX: acoustic_liquid_dsp.lmx:1692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1692)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_028aff9a92fc9a9b).

  <a id="reading-method-capi_028aff9a92fc9a9b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L16613)

  добавить callback с context

  **Форма вызова [`liquid_logger_add_callback`](../../docs/core_catalog/bindings/audio.lm2#L16613):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_add_callback(input__q input__callback input__context input__level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить callback с context

  </details>

  **Реализация C — варианты исходников:** [logging.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-461) · [logging.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-732)

  Источник: [logging.c:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-731) · [liquid.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-431) · [LMX adapter: audio.lm2:16601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16601)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cd0c12c009d1cd5f).

  <a id="reading-method-capi_cd0c12c009d1cd5f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L16641)

  добавить pointer файла, для которого будут добавляться журналы; используйте :api:`liquid_logger_close_file`, чтобы прекратить добавление в файл

  **Форма вызова [`liquid_logger_add_file`](../../docs/core_catalog/bindings/audio.lm2#L16641):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_add_file(input__q input__fid input__level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  добавить pointer файла, для которого будут добавляться журналы; когда файл закрыт, callback

  </details>

  **Реализация C — варианты исходников:** [logging.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-488) · [logging.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-739)

  Источник: [logging.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-738) · [liquid.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-441) · [LMX adapter: audio.lm2:16631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16631)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_38d0f7fd4dd6071a).

  <a id="reading-method-capi_38d0f7fd4dd6071a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L16534)

  открыть файл для добавления логов, вернув pointer на file handle (или NULL в случае ошибки); используйте :api:`liquid_logger_close_file`, чтобы прекратить добавление к файлу _fid : file handle _return : pointer FILE, если файл был успешно открыт для записи, в противном случае NULL

  **Форма вызова [`liquid_logger_add_filename`](../../docs/core_catalog/bindings/audio.lm2#L16534):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_add_filename(input__q input__filename input__level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  открыть файл для добавления логов, вернув pointer на file handle (или NULL в случае ошибки); когда файл закрыт, callback перестанет добавляться в файл

  </details>

  **Реализация C — варианты исходников:** [logging.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-496) · [logging.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-746)

  Источник: [logging.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-744) · [liquid.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-450) · [LMX adapter: audio.lm2:16522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16522)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fba2cd031025364d).

  <a id="reading-method-capi_fba2cd031025364d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L16626)

  закрыть файл и удалить из списка callback

  **Форма вызова [`liquid_logger_close_file`](../../docs/core_catalog/bindings/audio.lm2#L16626):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_close_file(input__q input__fid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  закрыть файл и удалить из списка callback

  </details>

  **Реализация C — варианты исходников:** [logging.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-512) · [logging.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-755)

  Источник: [logging.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-511) · [liquid.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-460) · [LMX adapter: audio.lm2:16618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16618)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fdc47baacf678fe3).

  <a id="reading-method-capi_fdc47baacf678fe3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_create`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_32a3f9c0da9f80a6)

  создать object журнала с parameter по умолчанию

  **Форма вызова `liquid_logger_create`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация C — варианты исходников:** [logging.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-286) · [logging.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-699)

  Источник: [liquid.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-394) · [Описание LMX: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1704) · [liquid.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-395) · [Описание LMX: acoustic_liquid_dsp.lmx:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=ru#line-1704)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_32a3f9c0da9f80a6).

  <a id="reading-method-capi_32a3f9c0da9f80a6"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9535)

  уничтожить object регистратора, освободив всю внутреннюю memory

  **Форма вызова [`liquid_logger_destroy`](../../docs/core_catalog/bindings/audio.lm2#L9535):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_destroy(input__q)
  ```

  **Реализация C — варианты исходников:** [logging.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-293) · [logging.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-706)

  Источник: [logging.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-705) · [liquid.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-397) · [LMX adapter: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_5f229153547284a0).

  <a id="reading-method-capi_5f229153547284a0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L9557)

  получить конфигурацию вывода

  **Форма вызова [`liquid_logger_get_config`](../../docs/core_catalog/bindings/audio.lm2#L9557):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_config(input_q)
  ```

  **Реализация C:** [logging.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-365)

  Источник: [logging.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-364) · [liquid.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-415) · [LMX adapter: audio.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_125a2bb08e851ddc).

  <a id="reading-method-capi_125a2bb08e851ddc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L9563)

  получить уровень регистрации для основного дисплея

  **Форма вызова [`liquid_logger_get_level`](../../docs/core_catalog/bindings/audio.lm2#L9563):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_level(input_q)
  ```

  **Реализация C:** [logging.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-349)

  Источник: [liquid.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-409) · [LMX adapter: audio.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9551) · [liquid.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-410) · [LMX adapter: audio.lm2:9551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9551)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f7a2691415b5a88).

  <a id="reading-method-capi_9f7a2691415b5a88"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L9573)

  получить количество используемых в данный момент callback. _return: количество используемых в данный момент callback.

  **Форма вызова [`liquid_logger_get_num_callbacks`](../../docs/core_catalog/bindings/audio.lm2#L9573):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_callbacks(input_q)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  получить количество callback, используемых в настоящее время

  </details>

  **Реализация C — варианты исходников:** [logging.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-571) · [logging.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-760)

  Источник: [logging.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-759) · [liquid.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-466) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_847ba0c6da7ad4fc).

  <a id="reading-method-capi_847ba0c6da7ad4fc"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L9579)

  получить количество зарегистрированных событий "debug". _return: количество зарегистрированных событий "debug".

  **Форма вызова [`liquid_logger_get_num_debug`](../../docs/core_catalog/bindings/audio.lm2#L9579):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_debug(input_q)
  ```

  **Реализация C:** [logging.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-596)

  Источник: [liquid.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-478) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-480) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ecedc556b816912a).

  <a id="reading-method-capi_ecedc556b816912a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L9585)

  получить количество зарегистрированных событий "error". _return: количество зарегистрированных событий "error".

  **Форма вызова [`liquid_logger_get_num_error`](../../docs/core_catalog/bindings/audio.lm2#L9585):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_error(input_q)
  ```

  **Реализация C:** [logging.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-611)

  Источник: [liquid.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-490) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-492) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_2b0defe42f87a078).

  <a id="reading-method-capi_2b0defe42f87a078"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L9591)

  получить общее количество событий журнала. _return: общее количество событий журнала.

  **Форма вызова [`liquid_logger_get_num_events`](../../docs/core_catalog/bindings/audio.lm2#L9591):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_events(input_q)
  ```

  **Реализация C:** [logging.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-583)

  Источник: [liquid.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-470) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-472) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6974ef998c9d0b09).

  <a id="reading-method-capi_6974ef998c9d0b09"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L9597)

  получить количество зарегистрированных событий "fatal". _return: количество зарегистрированных событий "fatal".

  **Форма вызова [`liquid_logger_get_num_fatal`](../../docs/core_catalog/bindings/audio.lm2#L9597):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_fatal(input_q)
  ```

  **Реализация C:** [logging.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-616)

  Источник: [liquid.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-494) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-496) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_249661479478034b).

  <a id="reading-method-capi_249661479478034b"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L9603)

  получить количество зарегистрированных событий "info". _return: количество зарегистрированных событий "info".

  **Форма вызова [`liquid_logger_get_num_info`](../../docs/core_catalog/bindings/audio.lm2#L9603):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_info(input_q)
  ```

  **Реализация C:** [logging.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-601)

  Источник: [liquid.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-482) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-484) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a829a7ad4a11e996).

  <a id="reading-method-capi_a829a7ad4a11e996"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L9609)

  получить количество зарегистрированных событий "trace". _return: количество зарегистрированных событий "trace".

  **Форма вызова [`liquid_logger_get_num_trace`](../../docs/core_catalog/bindings/audio.lm2#L9609):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_trace(input_q)
  ```

  **Реализация C:** [logging.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-591)

  Источник: [liquid.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-474) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-476) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_9f38fcd6afdb1aba).

  <a id="reading-method-capi_9f38fcd6afdb1aba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L9615)

  получить количество зарегистрированных событий "warning". _return: количество зарегистрированных событий "warning".

  **Форма вызова [`liquid_logger_get_num_warn`](../../docs/core_catalog/bindings/audio.lm2#L9615):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_get_num_warn(input_q)
  ```

  **Реализация C:** [logging.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-606)

  Источник: [liquid.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-486) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567) · [liquid.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-488) · [LMX adapter: audio.lm2:9567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9567)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07a649b84593c87e).

  <a id="reading-method-capi_07a649b84593c87e"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L9541)

  вывести информацию о регистраторе на стандартный вывод

  **Форма вызова [`liquid_logger_print`](../../docs/core_catalog/bindings/audio.lm2#L9541):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_print(input__q)
  ```

  **Реализация C — варианты исходников:** [logging.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-318) · [logging.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-714)

  Источник: [logging.c:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-713) · [liquid.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-403) · [LMX adapter: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_98062ca87ea320db).

  <a id="reading-method-capi_98062ca87ea320db"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L9547)

  сброс внутренних счетчиков object регистратора, уровень сброса, очистка callback

  **Форма вызова [`liquid_logger_reset`](../../docs/core_catalog/bindings/audio.lm2#L9547):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_reset(input__q)
  ```

  **Реализация C — варианты исходников:** [logging.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-299) · [logging.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-710)

  Источник: [logging.c:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-709) · [liquid.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-400) · [LMX adapter: audio.lm2:9529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-9529)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_b3a2c271af32cd27).

  <a id="reading-method-capi_b3a2c271af32cd27"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L16548)

  установить конфигурацию выходного дисплея

  **Форма вызова [`liquid_logger_set_config`](../../docs/core_catalog/bindings/audio.lm2#L16548):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_config(input_q input__config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  установить конфигурацию вывода

  </details>

  **Реализация C — варианты исходников:** [logging.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-356) · [logging.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-722)

  Источник: [logging.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-355) · [liquid.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-412) · [LMX adapter: audio.lm2:16539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16539)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6c897ab084f60e18).

  <a id="reading-method-capi_6c897ab084f60e18"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L16517)

  Настройте object журналирования на основе строки. Это устанавливает как отображение вывода, так и уровень, позволяющий легко анализировать командную строку.

  **Форма вызова [`liquid_logger_set_config_str`](../../docs/core_catalog/bindings/audio.lm2#L16517):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_config_str(input_q input__config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  настроить object на основе форматирования string

  </details>

  **Реализация C:** [logging.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-372)

  Источник: [logging.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-371) · [liquid.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-418) · [LMX adapter: audio.lm2:16507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_7f02f4f86cb41ea9).

  <a id="reading-method-capi_7f02f4f86cb41ea9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L16560)

  установить уровень журнала; любое значение ниже этого не будет зарегистрировано

  **Форма вызова [`liquid_logger_set_level`](../../docs/core_catalog/bindings/audio.lm2#L16560):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_level(input_q input__level)
  ```

  **Реализация C — варианты исходников:** [logging.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-335) · [logging.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-718)

  Источник: [logging.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-717) · [liquid.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-406) · [LMX adapter: audio.lm2:16552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16552)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_6743c215415dce50).

  <a id="reading-method-capi_6743c215415dce50"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L16596)

  добавить function lock с context

  **Форма вызова [`liquid_logger_set_lock`](../../docs/core_catalog/bindings/audio.lm2#L16596):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_logger_set_lock(input__q input__callback input__context)
  ```

  **Реализация C — варианты исходников:** [logging.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-451) · [logging.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=ru#line-726)

  Источник: [liquid.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-423) · [LMX adapter: audio.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16586) · [liquid.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-427) · [LMX adapter: audio.lm2:16586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-16586)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_dfae10e75f76c60d).

  <a id="reading-method-capi_dfae10e75f76c60d"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8448)

  нижняя неполная гамма-function

  **Форма вызова [`liquid_lowergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8448):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_lowergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-143)

  Источник: [math.gamma.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-142) · [liquid.h:7816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7816) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_c4989803c910f167).

  <a id="reading-method-capi_c4989803c910f167"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L30515)

  Треугольное окно

  **Форма вызова [`liquid_triangular`](../../docs/core_catalog/bindings/audio.lm2#L30515):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_triangular(input__i input__wlen input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Треугольное окно

  </details>

  **Реализация C:** [windows.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-326)

  Источник: [windows.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-325) · [liquid.h:7943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7943) · [LMX adapter: audio.lm2:30507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30507)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_e114ae788987a8b2).

  <a id="reading-method-capi_e114ae788987a8b2"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8456)

  верхняя неполная гамма-function

  **Форма вызова [`liquid_uppergammaf`](../../docs/core_catalog/bindings/audio.lm2#L8456):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_uppergammaf(input__z input__alpha)
  ```

  **Реализация C:** [math.gamma.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-149)

  Источник: [math.gamma.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-148) · [liquid.h:7819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7819) · [LMX adapter: audio.lm2:8424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8424)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fec19d525eeb5749).

  <a id="reading-method-capi_fec19d525eeb5749"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\sincf`](../../docs/core_catalog/bindings/audio.lm2#L8222)

  грех(пи х) / (пи х)

  **Форма вызова [`sincf`](../../docs/core_catalog/bindings/audio.lm2#L8222):**

  ```lm2
  audio.dsp\liquid_dsp\sincf(input__x)
  ```

  <a id="worked-capi_460fee59c444a0ba"></a>
  **Пример на LMX · `sincf`**

  Измерим отклонение результата `sincf` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio.dsp\liquid_dsp\sincf(_x), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить sinc(x) = sin(pi*x) / (pi*x)

  </details>

  **Реализация C:** [math.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-127)

  Источник: [math.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-126) · [liquid.h:7855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7855) · [LMX adapter: audio.lm2:8204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-8204)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_460fee59c444a0ba).

  <a id="reading-method-capi_460fee59c444a0ba"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\triangular`](../../docs/core_catalog/bindings/audio.lm2#L30522)

  **Форма вызова [`triangular`](../../docs/core_catalog/bindings/audio.lm2#L30522):**

  ```lm2
  audio.dsp\liquid_dsp\triangular(input__i input__wlen input__n)
  ```

  **Реализация C:** [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-392)

  Источник: [liquid.h:7982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7982) · [LMX adapter: audio.lm2:30507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30507) · [windows.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fwindows.c&lang=ru#line-392)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_07c890a0dfb9ccd0).

  <a id="reading-method-capi_07c890a0dfb9ccd0"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-phase"></a>
### Фаза, масштаб и единицы

| Аргументы | Назначение и использование |
| --- | --- |
| `_theta`, `_n` | Массив из `_n` фаз в радианах; `unwrap` изменяет его на месте, устраняя скачки на 2π. |
| `_v`, `_val`, `_unit`, `_scale` | Число для представления с масштабным множителем; `_unit`/`_scale` получают выбранную единицу и масштаб. |

- [`audio.dsp\liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L28520)

  преобразовать необработанное значение в величину в метрическом масштабе и вернуть префикс единицы измерения, например: 0.01397 -> 13.97 с единицей измерения 'm'

  **Форма вызова [`liquid_convert_units`](../../docs/core_catalog/bindings/audio.lm2#L28520):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_convert_units(input__v)
  ```

  <a id="worked-capi_915e5fd82b4d51c5"></a>
  **Пример на LMX · `liquid_convert_units`**

  Соберём входные данные для `liquid_convert_units` в одном описании метода.

  ```lm2
  ReadLiquidConvertUnits:
      _v :@float
      return: char
      run:
          return: audio.dsp\liquid_dsp\liquid_convert_units(_v)
  ```

  При вызове `run` получим значение типа `char`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  преобразовать необработанное значение в величину в метрическом масштабе и вернуть префикс единицы измерения
  пример: 0.01397 -> 13.97  с блоком 'm'

  </details>

  **Реализация C:** [utility.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-60)

  Источник: [utility.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-58) · [liquid.h:11001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-11001) · [LMX adapter: audio.lm2:28513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-28513)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_915e5fd82b4d51c5).

  <a id="reading-method-capi_915e5fd82b4d51c5"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14097)

  получить масштаб для константы, особенно для целей построения графиков

  **Форма вызова [`liquid_get_scale`](../../docs/core_catalog/bindings/audio.lm2#L14097):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_get_scale(input__val input__unit input__scale)
  ```

  **Реализация C:** [utility.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-40)

  Источник: [utility.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=ru#line-36) · [liquid.h:10993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10993) · [LMX adapter: audio.lm2:14087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-14087)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f0ea7408261cf456).

  <a id="reading-method-capi_f0ea7408261cf456"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L19333)

  НКО коммунальные услуги

  **Форма вызова [`liquid_unwrap_phase`](../../docs/core_catalog/bindings/audio.lm2#L19333):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unwrap_phase(input__theta input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  фаза разворачивания array (базовая)

  фаза разворачивания array (базовая)

  </details>

  **Реализация C:** [nco.utilities.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-38)

  Источник: [nco.utilities.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-37) · [liquid.h:10022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10022) · [LMX adapter: audio.lm2:19326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19326)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_fa32ce0658e16203).

  <a id="reading-method-capi_fa32ce0658e16203"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L19340)

  этап развертывания array (расширенный)

  **Форма вызова [`liquid_unwrap_phase2`](../../docs/core_catalog/bindings/audio.lm2#L19340):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unwrap_phase2(input__theta input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  фаза развертывания array (дополнительно) TODO: проверьте этот method

  </details>

  **Реализация C:** [nco.utilities.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-50)

  Источник: [nco.utilities.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fnco%2Fsrc%2Fnco.utilities.c&lang=ru#line-48) · [liquid.h:10027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-10027) · [LMX adapter: audio.lm2:19326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-19326)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_ff73819188aed6a9).

  <a id="reading-method-capi_ff73819188aed6a9"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

<a id="family-dsp-integer"></a>
### Целочисленные вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `_n`, `_p`, `_q`, `_base`, `_exp`, `_k`, `_x` | Целые аргументы факторизации, модульной степени, проверки простоты или битовой операции. |
| `_factors`, `_num_factors` | Массив найденных множителей и место для их количества. |

- [`audio.dsp\liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L25556)

  вычислить простые множители числа

  **Форма вызова [`liquid_factor`](../../docs/core_catalog/bindings/audio.lm2#L25556):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить простые множители числа

  </details>

  **Реализация C:** [modular_arithmetic.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-55)

  Источник: [modular_arithmetic.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-51) · [liquid.h:8192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8192) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25547)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_cddd8eb24e4207c8).

  <a id="reading-method-capi_cddd8eb24e4207c8"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30930)

  н!

  **Форма вызова [`liquid_factorialf`](../../docs/core_catalog/bindings/audio.lm2#L30930):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_factorialf(input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить _n!

  </details>

  **Реализация C:** [math.gamma.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-155)

  Источник: [math.gamma.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.gamma.c&lang=ru#line-154) · [liquid.h:7822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7822) · [LMX adapter: audio.lm2:30924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30924)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_f5e4b56cb9479d02).

  <a id="reading-method-capi_f5e4b56cb9479d02"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L31163)

  вычислить наибольший общий делитель между integer \(p\) и \(q\)

  **Форма вызова [`liquid_gcd`](../../docs/core_catalog/bindings/audio.lm2#L31163):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_gcd(input__p input__q)
  ```

  **Реализация C:** [modular_arithmetic.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-116)

  Источник: [modular_arithmetic.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-115) · [liquid.h:8208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8208) · [LMX adapter: audio.lm2:31156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31156)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a0e85fa013befd5a).

  <a id="reading-method-capi_a0e85fa013befd5a"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30950)

  число простое?

  **Форма вызова [`liquid_is_prime`](../../docs/core_catalog/bindings/audio.lm2#L30950):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_is_prime(input__n)
  ```

  <a id="worked-capi_a5f1c9643ff35e5f"></a>
  **Пример на LMX · `liquid_is_prime`**

  Проверим число 17 на простоту.

  ```lm2
  candidate :uint 17
  prime :int audio.dsp\liquid_dsp\liquid_is_prime(candidate)
  ```

  У 17 всего два положительных делителя, 1 и 17.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  определить, является ли число простым (медленный, простой method) https://en.ikipedia.org/wiki/Primality_test#Pseudocode (спасибо К. Розенбергу за подсказку)

  </details>

  **Реализация C:** [modular_arithmetic.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-34)

  Источник: [modular_arithmetic.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-31) · [liquid.h:8189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8189) · [LMX adapter: audio.lm2:30944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30944)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_a5f1c9643ff35e5f).

  <a id="reading-method-capi_a5f1c9643ff35e5f"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L30430)

  вычислить c = base^exp (модуль n)

  **Форма вызова [`liquid_modpow`](../../docs/core_catalog/bindings/audio.lm2#L30430):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_modpow(input__base input__exp input__n)
  ```

  **Реализация C:** [modular_arithmetic.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-147)

  Источник: [modular_arithmetic.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-146) · [liquid.h:8212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8212) · [LMX adapter: audio.lm2:30422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30422)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d915f05bf47dfe11).

  <a id="reading-method-capi_d915f05bf47dfe11"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30878)

  (n выберите k) = n! / (к! (н-к)!)

  **Форма вызова [`liquid_nchoosek`](../../docs/core_catalog/bindings/audio.lm2#L30878):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_nchoosek(input__n input__k)
  ```

  **Реализация C:** [math.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-159)

  Источник: [math.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-158) · [liquid.h:7861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7861) · [LMX adapter: audio.lm2:30871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30871)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_3565e3717a48edd3).

  <a id="reading-method-capi_3565e3717a48edd3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L31285)

  следующая степень 2 : y = ceil(log2(_x))

  **Форма вызова [`liquid_nextpow2`](../../docs/core_catalog/bindings/audio.lm2#L31285):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_nextpow2(input__x)
  ```

  **Реализация C:** [math.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-142)

  Источник: [math.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmath.c&lang=ru#line-141) · [liquid.h:7858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-7858) · [LMX adapter: audio.lm2:31254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-31254)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_12e5c14ec04c7a52).

  <a id="reading-method-capi_12e5c14ec04c7a52"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30855)

  найти наименьший примитивный корень из _n

  **Форма вызова [`liquid_primitive_root`](../../docs/core_catalog/bindings/audio.lm2#L30855):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_primitive_root(input__n)
  ```

  **Реализация C:** [modular_arithmetic.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-160)

  Источник: [modular_arithmetic.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-159) · [liquid.h:8217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8217) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30849)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_d5dfefec3fae9ef3).

  <a id="reading-method-capi_d5dfefec3fae9ef3"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30861)

  найти наименьший примитивный корень из _n, предполагая, что _n — простое число

  **Форма вызова [`liquid_primitive_root_prime`](../../docs/core_catalog/bindings/audio.lm2#L30861):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_primitive_root_prime(input__n)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  найти наименьший примитивный корень из _n (при условии, что _n — простое число)

  </details>

  **Реализация C:** [modular_arithmetic.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-167)

  Источник: [modular_arithmetic.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-166) · [liquid.h:8220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8220) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30849)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_24ed94b6a4e1b95c).

  <a id="reading-method-capi_24ed94b6a4e1b95c"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30867)

  function Эйлера

  **Форма вызова [`liquid_totient`](../../docs/core_catalog/bindings/audio.lm2#L30867):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_totient(input__n)
  ```

  **Реализация C:** [modular_arithmetic.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-225)

  Источник: [modular_arithmetic.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-224) · [liquid.h:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8223) · [LMX adapter: audio.lm2:30849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-30849)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_aa8317deb66ea162).

  <a id="reading-method-capi_aa8317deb66ea162"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

- [`audio.dsp\liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L25564)

  вычислить уникальные простые множители числа

  **Форма вызова [`liquid_unique_factor`](../../docs/core_catalog/bindings/audio.lm2#L25564):**

  ```lm2
  audio.dsp\liquid_dsp\liquid_unique_factor(input__n input__factors input__num_factors)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычислить уникальные простые множители числа

  </details>

  **Реализация C:** [modular_arithmetic.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-84)

  Источник: [modular_arithmetic.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fmodular_arithmetic.c&lang=ru#line-80) · [liquid.h:8200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=ru#line-8200) · [LMX adapter: audio.lm2:25547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-25547)

  [Полная справка](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.ru.md#method-capi_df25ac6d1b21dc00).

  <a id="reading-method-capi_df25ac6d1b21dc00"></a>

  [По теме: Как Fourier transform и wavelets показывают частоты и масштабы сигнала](../read.html?doc=html/reading/fourier.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Обработка сигналов](audio-dsp.ru.md)
