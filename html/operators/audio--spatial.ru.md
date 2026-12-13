# Пространственный звук

Пространственный звук — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Пространственная обработка связывает положение и направление источника с положением слушателя. Параметры затухания, направленности и Doppler задают изменение громкости и высоты; геометрические данные должны использовать одну систему координат.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L918) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L40562) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-spatial"></a>
## Пространственный звук


<a id="family-audio-gain"></a>
### Громкость и панорама

**Аргументы:** `pan_0_to_1` — Панорама музыки: 0 — левый канал, 1 — правый, 0.5 — центр.

- [`audio\cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1110)

  **Форма вызова [`cs_set_global_pan`](../../docs/core_catalog/bindings/audio.lm2#L1110):**

  ```lm2
  audio\cute_sound\cs_set_global_pan(input_pan_0_to_1)
  ```

  <a id="worked-capi_b76b4c8473298edc"></a>
  **Пример на LMX · `cs_set_global_pan`**

  Поместим звук в центр стереополя.

  ```lm2
  float: left := 0.0, right := 1.0
  audio\cute_sound\cs_set_global_pan((left + right) / 2.0)
  ```

  Положение 0,5 находится посередине между левым и правым краем.

  **Реализация в заголовке:** [cute_sound.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1160) · [Адаптер LMX: audio.lm2:1106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1106)

  Источник: [cute_sound.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-212) · [Адаптер LMX: audio.lm2:1106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1106)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_b76b4c8473298edc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

<a id="family-audio-sound"></a>
### Звуки и группы звуков

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `sound` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `pan`, `pan_0_to_1`, `panMode` | Панорама miniaudio: от −1 до 1; cute_sound `pan_0_to_1`: от 0 до 1. `panMode` выбирает способ распределения. |

- [`audio\cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1019)

  **Форма вызова [`cs_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L1019):**

  ```lm2
  audio\cute_sound\cs_sound_get_pan(input_sound)
  ```

  <a id="worked-capi_2f4fc24a5d806b69"></a>
  **Пример на LMX · `cs_sound_get_pan`**

  Измерим отклонение результата `cs_sound_get_pan` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio\cute_sound\cs_sound_get_pan(sound)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [cute_sound.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2330) · [Адаптер LMX: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1013)

  Источник: [cute_sound.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-328) · [Адаптер LMX: audio.lm2:1013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1013)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_2f4fc24a5d806b69).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1230)

  **Форма вызова [`cs_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L1230):**

  ```lm2
  audio\cute_sound\cs_sound_set_pan(input_sound input_pan_0_to_1)
  ```

  **Реализация в заголовке:** [cute_sound.h:2373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2373) · [Адаптер LMX: audio.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1223)

  Источник: [cute_sound.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-333) · [Адаптер LMX: audio.lm2:1223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1223)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_af8da3a693df7024).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53547)

  **Форма вызова [`ma_sound_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53547):**

  ```lm2
  audio\miniaudio\ma_sound_get_attenuation_model(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79321) · [Адаптер LMX: audio.lm2:53541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53541)

  Источник: [miniaudio.h:11445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11445) · [Адаптер LMX: audio.lm2:53541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53541) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6b723270316d07cd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46610)

  **Форма вызова [`ma_sound_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46610):**

  ```lm2
  audio\miniaudio\ma_sound_get_cone(input_pSound input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79447) · [Адаптер LMX: audio.lm2:46601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46601)

  Источник: [miniaudio.h:11459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11459) · [Адаптер LMX: audio.lm2:46601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46601) · [miniaudio.h:79447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79447) · [Адаптер LMX: audio.lm2:46601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46601)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2dbd98a6b6efb0db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53637)

  **Форма вызова [`ma_sound_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53637):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79285) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  Источник: [miniaudio.h:11441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11441) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cce8a8f37e4ad9a9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53483)

  **Форма вызова [`ma_sound_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53483):**

  ```lm2
  audio\miniaudio\ma_sound_get_directional_attenuation_factor(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79495) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471)

  Источник: [miniaudio.h:11463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11463) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_773bd4c043ec8a60).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53489)

  **Форма вызова [`ma_sound_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53489):**

  ```lm2
  audio\miniaudio\ma_sound_get_doppler_factor(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79477) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471)

  Источник: [miniaudio.h:11461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11461) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8bb820ff213efbc8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53519)

  **Форма вызова [`ma_sound_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53519):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79137) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471)

  Источник: [miniaudio.h:11427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11427) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53471)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a8196153d797637).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53585)

  **Форма вызова [`ma_sound_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53585):**

  ```lm2
  audio\miniaudio\ma_sound_get_pan_mode(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79155) · [Адаптер LMX: audio.lm2:53579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53579)

  Источник: [miniaudio.h:11429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11429) · [Адаптер LMX: audio.lm2:53579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53579) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53579)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c13395f9df238e47).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53649)

  **Форма вызова [`ma_sound_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53649):**

  ```lm2
  audio\miniaudio\ma_sound_get_position(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79267) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  Источник: [miniaudio.h:11439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11439) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eac624510cc8f760).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53595)

  **Форма вызова [`ma_sound_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53595):**

  ```lm2
  audio\miniaudio\ma_sound_get_positioning(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79339) · [Адаптер LMX: audio.lm2:53589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53589)

  Источник: [miniaudio.h:11447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11447) · [Адаптер LMX: audio.lm2:53589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53589) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53589)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b8f512d7d72f1f7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53655)

  **Форма вызова [`ma_sound_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53655):**

  ```lm2
  audio\miniaudio\ma_sound_get_velocity(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79303) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  Источник: [miniaudio.h:11443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11443) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a317f64e154886c1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53750)

  **Форма вызова [`ma_sound_group_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53750):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_attenuation_model(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80028) · [Адаптер LMX: audio.lm2:53744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53744)

  Источник: [miniaudio.h:11517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11517) · [Адаптер LMX: audio.lm2:53744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53744) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53744)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d1d89040ffa5c443).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46571)

  **Форма вызова [`ma_sound_group_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46571):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_cone(input_pGroup input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:80098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80098) · [Адаптер LMX: audio.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46562)

  Источник: [miniaudio.h:11531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11531) · [Адаптер LMX: audio.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46562) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:46562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46562)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b7286e74803926ed).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53822)

  **Форма вызова [`ma_sound_group_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53822):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80008) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  Источник: [miniaudio.h:11513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11513) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0d2a58729ef9e703).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53686)

  **Форма вызова [`ma_sound_group_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53686):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_directional_attenuation_factor(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80118) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680)

  Источник: [miniaudio.h:11535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11535) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fc5e3c2ebb0b7143).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53692)

  **Форма вызова [`ma_sound_group_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53692):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_doppler_factor(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80108) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680)

  Источник: [miniaudio.h:11533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11533) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_02e8ca186de5bda6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53722)

  **Форма вызова [`ma_sound_group_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53722):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79938) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680)

  Источник: [miniaudio.h:11499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11499) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53680)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a5101d57d7e7e528).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53776)

  **Форма вызова [`ma_sound_group_get_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L53776):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pan_mode(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79948) · [Адаптер LMX: audio.lm2:53770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53770)

  Источник: [miniaudio.h:11501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11501) · [Адаптер LMX: audio.lm2:53770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53770) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53770)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_708d54b40d5af4a8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53834)

  **Форма вызова [`ma_sound_group_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53834):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_position(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79998) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  Источник: [miniaudio.h:11511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11511) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d7fd477cf8f010b4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53786)

  **Форма вызова [`ma_sound_group_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53786):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_positioning(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80038) · [Адаптер LMX: audio.lm2:53780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53780)

  Источник: [miniaudio.h:11519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11519) · [Адаптер LMX: audio.lm2:53780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53780) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53780)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_94971a97c24b60da).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53840)

  **Форма вызова [`ma_sound_group_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53840):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_velocity(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80018) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  Источник: [miniaudio.h:11515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11515) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b6accbaee33bc6c2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53766)

  **Форма вызова [`ma_sound_group_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53766):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_spatialization_enabled(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79968) · [Адаптер LMX: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53754)

  Источник: [miniaudio.h:11505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11505) · [Адаптер LMX: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53754) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53754)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a342486f47f8cf7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51623)

  **Форма вызова [`ma_sound_group_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51623):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_attenuation_model(input_pGroup input_attenuationModel)
  ```

  **Реализация в заголовке:** [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80023) · [Адаптер LMX: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616)

  Источник: [miniaudio.h:11516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11516) · [Адаптер LMX: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616) · [miniaudio.h:80023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80023) · [Адаптер LMX: audio.lm2:51616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51616)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5d0b1bd8b274d343).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51549)

  **Форма вызова [`ma_sound_group_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51549):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_cone(input_pGroup input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80093) · [Адаптер LMX: audio.lm2:51540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51540)

  Источник: [miniaudio.h:11530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11530) · [Адаптер LMX: audio.lm2:51540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51540) · [miniaudio.h:80093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80093) · [Адаптер LMX: audio.lm2:51540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51540)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bf20cb0f0c0b5225).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51562)

  **Форма вызова [`ma_sound_group_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51562):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_direction(input_pGroup input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:80003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80003) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553)

  Источник: [miniaudio.h:11512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11512) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_23ebaf1ae4af310b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51435)

  **Форма вызова [`ma_sound_group_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51435):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_directional_attenuation_factor(input_pGroup input_directionalAttenuationFactor)
  ```

  **Реализация в заголовке:** [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80113) · [Адаптер LMX: audio.lm2:51428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51428)

  Источник: [miniaudio.h:11534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11534) · [Адаптер LMX: audio.lm2:51428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51428) · [miniaudio.h:80113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80113) · [Адаптер LMX: audio.lm2:51428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51428)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_388edd3173991910).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51446)

  **Форма вызова [`ma_sound_group_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51446):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_doppler_factor(input_pGroup input_dopplerFactor)
  ```

  **Реализация в заголовке:** [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80103) · [Адаптер LMX: audio.lm2:51439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51439)

  Источник: [miniaudio.h:11532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11532) · [Адаптер LMX: audio.lm2:51439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51439) · [miniaudio.h:80103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80103) · [Адаптер LMX: audio.lm2:51439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51439)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a2e4762f250a482a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51501)

  **Форма вызова [`ma_sound_group_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51501):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan(input_pGroup input_pan)
  ```

  **Реализация в заголовке:** [miniaudio.h:79933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79933) · [Адаптер LMX: audio.lm2:51494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51494)

  Источник: [miniaudio.h:11498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11498) · [Адаптер LMX: audio.lm2:51494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51494) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51494)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1065500386bffa2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51647)

  **Форма вызова [`ma_sound_group_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51647):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pan_mode(input_pGroup input_panMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:79943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79943) · [Адаптер LMX: audio.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51640)

  Источник: [miniaudio.h:11500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11500) · [Адаптер LMX: audio.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51640) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51640)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6d4601eb5b39e4a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51571)

  **Форма вызова [`ma_sound_group_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51571):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_position(input_pGroup input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:79993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79993) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553)

  Источник: [miniaudio.h:11510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11510) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2d7f3b06a31fc7ad).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51660)

  **Форма вызова [`ma_sound_group_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51660):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_positioning(input_pGroup input_positioning)
  ```

  **Реализация в заголовке:** [miniaudio.h:80033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80033) · [Адаптер LMX: audio.lm2:51652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51652)

  Источник: [miniaudio.h:11518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11518) · [Адаптер LMX: audio.lm2:51652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51652) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51652)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2a7751fc2b8e1c70).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51635)

  **Форма вызова [`ma_sound_group_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51635):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_spatialization_enabled(input_pGroup input_enabled)
  ```

  **Реализация в заголовке:** [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79963) · [Адаптер LMX: audio.lm2:51628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51628)

  Источник: [miniaudio.h:11504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11504) · [Адаптер LMX: audio.lm2:51628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51628) · [miniaudio.h:79963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79963) · [Адаптер LMX: audio.lm2:51628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51628)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_588ceea65b0b2bcf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51580)

  **Форма вызова [`ma_sound_group_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51580):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_velocity(input_pGroup input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:80013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80013) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553)

  Источник: [miniaudio.h:11514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11514) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51553)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_774d7582612229dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53575)

  **Форма вызова [`ma_sound_is_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53575):**

  ```lm2
  audio\miniaudio\ma_sound_is_spatialization_enabled(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79195) · [Адаптер LMX: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53551)

  Источник: [miniaudio.h:11433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11433) · [Адаптер LMX: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53551) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53551)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3b005d9caf0a53f4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51725)

  **Форма вызова [`ma_sound_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L51725):**

  ```lm2
  audio\miniaudio\ma_sound_set_attenuation_model(input_pSound input_attenuationModel)
  ```

  **Реализация в заголовке:** [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79312) · [Адаптер LMX: audio.lm2:51718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51718)

  Источник: [miniaudio.h:11444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11444) · [Адаптер LMX: audio.lm2:51718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51718) · [miniaudio.h:79312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79312) · [Адаптер LMX: audio.lm2:51718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51718)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e4502218039b860c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51326)

  **Форма вызова [`ma_sound_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L51326):**

  ```lm2
  audio\miniaudio\ma_sound_set_cone(input_pSound input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79438) · [Адаптер LMX: audio.lm2:51317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51317)

  Источник: [miniaudio.h:11458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11458) · [Адаптер LMX: audio.lm2:51317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51317) · [miniaudio.h:79438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79438) · [Адаптер LMX: audio.lm2:51317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51317)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7f83cd270cf52b45).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51339)

  **Форма вызова [`ma_sound_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L51339):**

  ```lm2
  audio\miniaudio\ma_sound_set_direction(input_pSound input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:79276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79276) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330)

  Источник: [miniaudio.h:11440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11440) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1154da2a655f6808).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51199)

  **Форма вызова [`ma_sound_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51199):**

  ```lm2
  audio\miniaudio\ma_sound_set_directional_attenuation_factor(input_pSound input_directionalAttenuationFactor)
  ```

  **Реализация в заголовке:** [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79486) · [Адаптер LMX: audio.lm2:51192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51192)

  Источник: [miniaudio.h:11462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11462) · [Адаптер LMX: audio.lm2:51192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51192) · [miniaudio.h:79486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79486) · [Адаптер LMX: audio.lm2:51192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51192)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_93a493f9b20454fd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51210)

  **Форма вызова [`ma_sound_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51210):**

  ```lm2
  audio\miniaudio\ma_sound_set_doppler_factor(input_pSound input_dopplerFactor)
  ```

  **Реализация в заголовке:** [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79468) · [Адаптер LMX: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51203)

  Источник: [miniaudio.h:11460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11460) · [Адаптер LMX: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51203) · [miniaudio.h:79468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79468) · [Адаптер LMX: audio.lm2:51203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51203)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4d7ce3c6958b31c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51265)

  **Форма вызова [`ma_sound_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L51265):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan(input_pSound input_pan)
  ```

  **Реализация в заголовке:** [miniaudio.h:79128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79128) · [Адаптер LMX: audio.lm2:51258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51258)

  Источник: [miniaudio.h:11426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11426) · [Адаптер LMX: audio.lm2:51258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51258) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51258)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_17dc83d346219229).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51760)

  **Форма вызова [`ma_sound_set_pan_mode`](../../docs/core_catalog/bindings/audio.lm2#L51760):**

  ```lm2
  audio\miniaudio\ma_sound_set_pan_mode(input_pSound input_panMode)
  ```

  **Реализация в заголовке:** [miniaudio.h:79146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79146) · [Адаптер LMX: audio.lm2:51753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51753)

  Источник: [miniaudio.h:11428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11428) · [Адаптер LMX: audio.lm2:51753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51753) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51753)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6e6abc972df15d1d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51348)

  **Форма вызова [`ma_sound_set_position`](../../docs/core_catalog/bindings/audio.lm2#L51348):**

  ```lm2
  audio\miniaudio\ma_sound_set_position(input_pSound input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:79258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79258) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330)

  Источник: [miniaudio.h:11438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11438) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c85ede509dfa6dec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51773)

  **Форма вызова [`ma_sound_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L51773):**

  ```lm2
  audio\miniaudio\ma_sound_set_positioning(input_pSound input_positioning)
  ```

  **Реализация в заголовке:** [miniaudio.h:79330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79330) · [Адаптер LMX: audio.lm2:51765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51765)

  Источник: [miniaudio.h:11446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11446) · [Адаптер LMX: audio.lm2:51765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51765) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51765)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3d7d378a8247cc7f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51737)

  **Форма вызова [`ma_sound_set_spatialization_enabled`](../../docs/core_catalog/bindings/audio.lm2#L51737):**

  ```lm2
  audio\miniaudio\ma_sound_set_spatialization_enabled(input_pSound input_enabled)
  ```

  **Реализация в заголовке:** [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79186) · [Адаптер LMX: audio.lm2:51730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51730)

  Источник: [miniaudio.h:11432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11432) · [Адаптер LMX: audio.lm2:51730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51730) · [miniaudio.h:79186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79186) · [Адаптер LMX: audio.lm2:51730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51730)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2e33e4b2a6b8b26e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51357)

  **Форма вызова [`ma_sound_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L51357):**

  ```lm2
  audio\miniaudio\ma_sound_set_velocity(input_pSound input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:79294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79294) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330)

  Источник: [miniaudio.h:11442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11442) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9147518248c54499).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-channels"></a>
### Каналы и их расположение

| Аргументы | Назначение и использование |
| --- | --- |
| `pPanner`, `pConfig` | Состояние и настройки распределения каналов. |
| `pan`, `mode` | Панорама от −1 (лево) до 1 (право) и режим распределения. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channels` | PCM-буферы, число кадров и каналов. |
| `pChannelMap`, `channelPosition`, `channel`, `pChannelIndex` | Карта каналов, искомая позиция/индекс и место для найденного индекса. |

- [`audio\ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43942)

  Помощник для определения того, присутствует ли канал в данной карте каналов.

  **Форма вызова [`ma_channel_map_contains_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43942):**

  ```lm2
  audio\miniaudio\ma_channel_map_contains_channel_position(input_channels input_pChannelMap input_channelPosition)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer карты каналов должен иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58104) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931)

  Источник: [miniaudio.h:5782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5782) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931) · [miniaudio.h:5787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5787) · [Адаптер LMX: audio.lm2:43931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a2fec6b1672d9413).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43961)

  Найдите положение канала на данной карте каналов. Возвращает MA_TRUE, если канал найден; MA_FALSE иначе. index канала выводится в `pChannelIndex`.

  **Форма вызова [`ma_channel_map_find_channel_position`](../../docs/core_catalog/bindings/audio.lm2#L43961):**

  ```lm2
  audio\miniaudio\ma_channel_map_find_channel_position(input_channels input_pChannelMap input_channelPosition input_pChannelIndex)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer карты каналов должен иметь емкость не менее `channels`.

  </details>

  **Реализация в заголовке:** [miniaudio.h:58109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58109) · [Адаптер LMX: audio.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43947)

  Источник: [miniaudio.h:5789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5789) · [Адаптер LMX: audio.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43947) · [miniaudio.h:5795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5795) · [Адаптер LMX: audio.lm2:43947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43947)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6d8b74270b8b015f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L40871)

  Получает удобочитаемую версию позиции канала.

  **Форма вызова [`ma_channel_position_to_string`](../../docs/core_catalog/bindings/audio.lm2#L40871):**

  ```lm2
  audio\miniaudio\ma_channel_position_to_string(input_channel)
  ```

  <a id="worked-capi_4f1541dc58a1e028"></a>
  **Пример на LMX · `ma_channel_position_to_string`**

  Подпишем передний левый канал. В перечислении miniaudio ему соответствует номер 2.

  ```lm2
  ChannelName:
      return: const: @char
      run:
          audio\miniaudio\ma_channel: channel := 2
          return: audio\miniaudio\ma_channel_position_to_string(channel)
  ```

  Получим строку CHANNEL_FRONT_LEFT. Это обозначение положения динамика.

  **Реализация в заголовке:** [miniaudio.h:58169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-58169) · [Адаптер LMX: audio.lm2:40865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40865)

  Источник: [miniaudio.h:5806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5806) · [Адаптер LMX: audio.lm2:40865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40865) · [miniaudio.h:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5809) · [Адаптер LMX: audio.lm2:40865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-40865)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4f1541dc58a1e028).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43225)

  **Форма вызова [`ma_panner_config_init`](../../docs/core_catalog/bindings/audio.lm2#L43225):**

  ```lm2
  audio\miniaudio\ma_panner_config_init(input_format input_channels)
  ```

  **Реализация в заголовке:** [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51277) · [Адаптер LMX: audio.lm2:43218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43218)

  Источник: [miniaudio.h:5090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5090) · [Адаптер LMX: audio.lm2:43218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43218) · [miniaudio.h:51277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51277) · [Адаптер LMX: audio.lm2:43218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43218)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a2d142388f417499).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L53344)

  **Форма вызова [`ma_panner_get_mode`](../../docs/core_catalog/bindings/audio.lm2#L53344):**

  ```lm2
  audio\miniaudio\ma_panner_get_mode(input_pPanner)
  ```

  **Реализация в заголовке:** [miniaudio.h:51455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51455) · [Адаптер LMX: audio.lm2:53338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53338)

  Источник: [miniaudio.h:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5104) · [Адаптер LMX: audio.lm2:53338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53338) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5088) · [Адаптер LMX: audio.lm2:53338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53338)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_acd4e269377cdfb9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53334)

  **Форма вызова [`ma_panner_get_pan`](../../docs/core_catalog/bindings/audio.lm2#L53334):**

  ```lm2
  audio\miniaudio\ma_panner_get_pan(input_pPanner)
  ```

  **Реализация в заголовке:** [miniaudio.h:51473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51473) · [Адаптер LMX: audio.lm2:53328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53328)

  Источник: [miniaudio.h:5106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5106) · [Адаптер LMX: audio.lm2:53328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53328) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5088) · [Адаптер LMX: audio.lm2:53328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53328)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_079d39a3ad42c0ba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L46317)

  **Форма вызова [`ma_panner_init`](../../docs/core_catalog/bindings/audio.lm2#L46317):**

  ```lm2
  audio\miniaudio\ma_panner_init(input_pConfig input_pPanner)
  ```

  **Реализация в заголовке:** [miniaudio.h:51291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51291) · [Адаптер LMX: audio.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46308)

  Источник: [miniaudio.h:5101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5101) · [Адаптер LMX: audio.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46308) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5088) · [Адаптер LMX: audio.lm2:46308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46308)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5c1125d7f9bf738f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50006)

  **Форма вызова [`ma_panner_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50006):**

  ```lm2
  audio\miniaudio\ma_panner_process_pcm_frames(input_pPanner input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51420) · [Адаптер LMX: audio.lm2:49992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49992)

  Источник: [miniaudio.h:5102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5102) · [Адаптер LMX: audio.lm2:49992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49992) · [miniaudio.h:51420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51420) · [Адаптер LMX: audio.lm2:49992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49992)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_39a00eaaa2cccfbf).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49987)

  **Форма вызова [`ma_panner_set_mode`](../../docs/core_catalog/bindings/audio.lm2#L49987):**

  ```lm2
  audio\miniaudio\ma_panner_set_mode(input_pPanner input_mode)
  ```

  **Реализация в заголовке:** [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51446) · [Адаптер LMX: audio.lm2:49980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49980)

  Источник: [miniaudio.h:5103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5103) · [Адаптер LMX: audio.lm2:49980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49980) · [miniaudio.h:51446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51446) · [Адаптер LMX: audio.lm2:49980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49980)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ab568f8c76eaac53).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49975)

  **Форма вызова [`ma_panner_set_pan`](../../docs/core_catalog/bindings/audio.lm2#L49975):**

  ```lm2
  audio\miniaudio\ma_panner_set_pan(input_pPanner input_pan)
  ```

  **Реализация в заголовке:** [miniaudio.h:51464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51464) · [Адаптер LMX: audio.lm2:49968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49968)

  Источник: [miniaudio.h:5105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5105) · [Адаптер LMX: audio.lm2:49968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49968) · [miniaudio.h:5088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5088) · [Адаптер LMX: audio.lm2:49968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49968)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8203ea9afe1772c0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-engine"></a>
### Движок

| Аргументы | Назначение и использование |
| --- | --- |
| `pEngine`, `listenerIndex` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z`, `absolutePosX`, `absolutePosY`, `absolutePosZ` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |

- [`audio\ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L45197)

  **Форма вызова [`ma_engine_find_closest_listener`](../../docs/core_catalog/bindings/audio.lm2#L45197):**

  ```lm2
  audio\miniaudio\ma_engine_find_closest_listener(input_pEngine input_absolutePosX input_absolutePosY input_absolutePosZ)
  ```

  **Реализация в заголовке:** [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78364) · [Адаптер LMX: audio.lm2:45187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45187)

  Источник: [miniaudio.h:11387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11387) · [Адаптер LMX: audio.lm2:45187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45187) · [miniaudio.h:78364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78364) · [Адаптер LMX: audio.lm2:45187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45187)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ae33d21dcffebe79).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L53093)

  **Форма вызова [`ma_engine_get_listener_count`](../../docs/core_catalog/bindings/audio.lm2#L53093):**

  ```lm2
  audio\miniaudio\ma_engine_get_listener_count(input_pEngine)
  ```

  <a id="worked-capi_d741bd2febb61f89"></a>
  **Пример на LMX · `ma_engine_get_listener_count`**

  На разделённом экране у каждого игрока своя точка прослушивания. Проверим, настроены ли две такие точки.

  ```lm2
  StereoView:
      const: @audio\miniaudio\ma_engine: engine
      return: int
      run:
          audio\miniaudio\ma_uint32: listeners := audio\miniaudio\ma_engine_get_listener_count(engine)
          return: listeners >= 2
  ```

  Движок с одним слушателем вернёт ложь, даже при стереовыводе.

  **Реализация в заголовке:** [miniaudio.h:78355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78355) · [Адаптер LMX: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53081)

  Источник: [miniaudio.h:11386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11386) · [Адаптер LMX: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53081) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:53081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53081)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d741bd2febb61f89).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45259)

  **Форма вызова [`ma_engine_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L45259):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_cone(input_pEngine input_listenerIndex input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78452) · [Адаптер LMX: audio.lm2:45248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45248)

  Источник: [miniaudio.h:11395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11395) · [Адаптер LMX: audio.lm2:45248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45248) · [miniaudio.h:78452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78452) · [Адаптер LMX: audio.lm2:45248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45248)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6cb0db50a8ac2bfa).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L45222)

  **Форма вызова [`ma_engine_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L45222):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_direction(input_pEngine input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78416) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  Источник: [miniaudio.h:11391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11391) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214) · [miniaudio.h:78416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78416) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_97c6572ac724f9c4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L45229)

  **Форма вызова [`ma_engine_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L45229):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_position(input_pEngine input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78398) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  Источник: [miniaudio.h:11389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11389) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214) · [miniaudio.h:78398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78398) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_314be0b86efa28b8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45236)

  **Форма вызова [`ma_engine_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L45236):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_velocity(input_pEngine input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78434) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  Источник: [miniaudio.h:11393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11393) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214) · [miniaudio.h:78434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78434) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a78994b87f7ae6c6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45243)

  **Форма вызова [`ma_engine_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L45243):**

  ```lm2
  audio\miniaudio\ma_engine_listener_get_world_up(input_pEngine input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78482) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  Источник: [miniaudio.h:11397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11397) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214) · [miniaudio.h:78482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78482) · [Адаптер LMX: audio.lm2:45214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45214)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e4accfe915e0cc20).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45210)

  **Форма вызова [`ma_engine_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L45210):**

  ```lm2
  audio\miniaudio\ma_engine_listener_is_enabled(input_pEngine input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78500) · [Адаптер LMX: audio.lm2:45202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45202)

  Источник: [miniaudio.h:11399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11399) · [Адаптер LMX: audio.lm2:45202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45202) · [miniaudio.h:78500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78500) · [Адаптер LMX: audio.lm2:45202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45202)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f45c476a014b171f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48250)

  **Форма вызова [`ma_engine_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L48250):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_cone(input_pEngine input_listenerIndex input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78443) · [Адаптер LMX: audio.lm2:48239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48239)

  Источник: [miniaudio.h:11394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11394) · [Адаптер LMX: audio.lm2:48239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48239) · [miniaudio.h:78443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78443) · [Адаптер LMX: audio.lm2:48239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48239)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8abf044abf7869d0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48265)

  **Форма вызова [`ma_engine_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L48265):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_direction(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78407) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  Источник: [miniaudio.h:11390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11390) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254) · [miniaudio.h:78407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78407) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_775d2ce4a74578c9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48309)

  **Форма вызова [`ma_engine_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L48309):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_enabled(input_pEngine input_listenerIndex input_isEnabled)
  ```

  **Реализация в заголовке:** [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78491) · [Адаптер LMX: audio.lm2:48300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48300)

  Источник: [miniaudio.h:11398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11398) · [Адаптер LMX: audio.lm2:48300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48300) · [miniaudio.h:78491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78491) · [Адаптер LMX: audio.lm2:48300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48300)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8a5f4fa8d5e4211a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48275)

  **Форма вызова [`ma_engine_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L48275):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_position(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78389) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  Источник: [miniaudio.h:11388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11388) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254) · [miniaudio.h:78389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78389) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_baf56f70438259d8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48285)

  **Форма вызова [`ma_engine_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L48285):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_velocity(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78425) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  Источник: [miniaudio.h:11392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11392) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254) · [miniaudio.h:78425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78425) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fe8667a9570c1ab3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48295)

  **Форма вызова [`ma_engine_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L48295):**

  ```lm2
  audio\miniaudio\ma_engine_listener_set_world_up(input_pEngine input_listenerIndex input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78473) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  Источник: [miniaudio.h:11396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11396) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254) · [miniaudio.h:78473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78473) · [Адаптер LMX: audio.lm2:48254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48254)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8193eb0187d0f63a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-listener"></a>
### Слушатель

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `pListener`, `listenerIndex` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `channelsOut` | Вход/выход пространственной обработки, число PCM-кадров и каналов на каждой стороне. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53643)

  **Форма вызова [`ma_sound_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53643):**

  ```lm2
  audio\miniaudio\ma_sound_get_direction_to_listener(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79239) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  Источник: [miniaudio.h:11437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11437) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53631)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2ca73dbab0fde1b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53605)

  **Форма вызова [`ma_sound_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53605):**

  ```lm2
  audio\miniaudio\ma_sound_get_listener_index(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79222) · [Адаптер LMX: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53599)

  Источник: [miniaudio.h:11436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11436) · [Адаптер LMX: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53599) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0a91d943b2c7e83d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53611)

  **Форма вызова [`ma_sound_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53611):**

  ```lm2
  audio\miniaudio\ma_sound_get_pinned_listener_index(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79213) · [Адаптер LMX: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53599)

  Источник: [miniaudio.h:11435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11435) · [Адаптер LMX: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53599) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:53599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53599)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fd8890ac99efa8ed).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53828)

  **Форма вызова [`ma_sound_group_get_direction_to_listener`](../../docs/core_catalog/bindings/audio.lm2#L53828):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_direction_to_listener(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79988) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  Источник: [miniaudio.h:11509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11509) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53816)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0a1749ab15da54f1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53796)

  **Форма вызова [`ma_sound_group_get_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53796):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_listener_index(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79983) · [Адаптер LMX: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53790)

  Источник: [miniaudio.h:11508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11508) · [Адаптер LMX: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53790) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f0f1836066f14654).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53802)

  **Форма вызова [`ma_sound_group_get_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L53802):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pinned_listener_index(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79978) · [Адаптер LMX: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53790)

  Источник: [miniaudio.h:11507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11507) · [Адаптер LMX: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53790) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:53790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53790)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6948b25c30b56578).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51672)

  **Форма вызова [`ma_sound_group_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51672):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pinned_listener_index(input_pGroup input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79973) · [Адаптер LMX: audio.lm2:51665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51665)

  Источник: [miniaudio.h:11506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11506) · [Адаптер LMX: audio.lm2:51665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51665) · [miniaudio.h:79973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79973) · [Адаптер LMX: audio.lm2:51665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51665)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a9643dde75c98162).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51800)

  **Форма вызова [`ma_sound_set_pinned_listener_index`](../../docs/core_catalog/bindings/audio.lm2#L51800):**

  ```lm2
  audio\miniaudio\ma_sound_set_pinned_listener_index(input_pSound input_listenerIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79204) · [Адаптер LMX: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51793)

  Источник: [miniaudio.h:11434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11434) · [Адаптер LMX: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51793) · [miniaudio.h:79204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79204) · [Адаптер LMX: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51793)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_df7628aaff151465).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42777)

  **Форма вызова [`ma_spatializer_listener_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42777):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_config_init(input_channelsOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51945) · [Адаптер LMX: audio.lm2:42772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42772)

  Источник: [miniaudio.h:5185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5185) · [Адаптер LMX: audio.lm2:42772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42772) · [miniaudio.h:51945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51945) · [Адаптер LMX: audio.lm2:42772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42772)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_78365e9d774232a9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54945)

  **Форма вызова [`ma_spatializer_listener_get_channel_map`](../../docs/core_catalog/bindings/audio.lm2#L54945):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_channel_map(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52100) · [Адаптер LMX: audio.lm2:54939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54939)

  Источник: [miniaudio.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5205) · [Адаптер LMX: audio.lm2:54939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54939) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:54939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-54939)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e10b865fbace0e57).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46765)

  **Форма вызова [`ma_spatializer_listener_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46765):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_cone(input_pListener input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52120) · [Адаптер LMX: audio.lm2:46756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46756)

  Источник: [miniaudio.h:5207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5207) · [Адаптер LMX: audio.lm2:46756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46756) · [miniaudio.h:52120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52120) · [Адаптер LMX: audio.lm2:46756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46756)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4901168c56cec579).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53986)

  **Форма вызова [`ma_spatializer_listener_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53986):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_direction(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52166) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  Источник: [miniaudio.h:5211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5211) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3b534c02af444b57).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46751)

  **Форма вызова [`ma_spatializer_listener_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46751):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_9ab380350d17bf52"></a>
  **Пример на LMX · `ma_spatializer_listener_get_heap_size`**

  Для слушателя с шестью каналами вывода проверим, хватит ли 128 байтов на его настройки в памяти.

  ```lm2
  ListenerLayout:
      const: @audio\miniaudio\ma_spatializer_listener_config: listener
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_spatializer_listener_get_heap_size(listener, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 128
  ```

  Запрошенный размер зависит от схемы вывода. При переходе на стерео его можно уточнить повторно.

  **Реализация в заголовке:** [miniaudio.h:51993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-51993) · [Адаптер LMX: audio.lm2:46742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46742)

  Источник: [miniaudio.h:5201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5201) · [Адаптер LMX: audio.lm2:46742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46742) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5183) · [Адаптер LMX: audio.lm2:46742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46742)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9ab380350d17bf52).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53992)

  **Форма вызова [`ma_spatializer_listener_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53992):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_position(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52148) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  Источник: [miniaudio.h:5209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5209) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_86f1f8d504d0a7b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53966)

  **Форма вызова [`ma_spatializer_listener_get_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L53966):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_speed_of_sound(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52202) · [Адаптер LMX: audio.lm2:53960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53960)

  Источник: [miniaudio.h:5215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5215) · [Адаптер LMX: audio.lm2:53960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53960) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:53960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53960)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_aa430bef239d0bab).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53998)

  **Форма вызова [`ma_spatializer_listener_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53998):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_velocity(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52184) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  Источник: [miniaudio.h:5213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5213) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b5fe9a3c308ea332).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L54004)

  **Форма вызова [`ma_spatializer_listener_get_world_up`](../../docs/core_catalog/bindings/audio.lm2#L54004):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_get_world_up(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52220) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  Источник: [miniaudio.h:5217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5217) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:53980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53980)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bd376b9afb7c9343).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46737)

  **Форма вызова [`ma_spatializer_listener_init`](../../docs/core_catalog/bindings/audio.lm2#L46737):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init(input_pConfig input_pAllocationCallbacks input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52059) · [Адаптер LMX: audio.lm2:46725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46725)

  Источник: [miniaudio.h:5203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5203) · [Адаптер LMX: audio.lm2:46725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46725) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:46725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_158170ec807aceec).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46720)

  **Форма вызова [`ma_spatializer_listener_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46720):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_init_preallocated(input_pConfig input_pHeap input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52014) · [Адаптер LMX: audio.lm2:46708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46708)

  Источник: [miniaudio.h:5202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5202) · [Адаптер LMX: audio.lm2:46708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46708) · [miniaudio.h:5183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5183) · [Адаптер LMX: audio.lm2:46708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a8540b12fcf7d285).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53976)

  **Форма вызова [`ma_spatializer_listener_is_enabled`](../../docs/core_catalog/bindings/audio.lm2#L53976):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_is_enabled(input_pListener)
  ```

  **Реализация в заголовке:** [miniaudio.h:52238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52238) · [Адаптер LMX: audio.lm2:53970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53970)

  Источник: [miniaudio.h:5219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5219) · [Адаптер LMX: audio.lm2:53970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53970) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:53970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53970)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_67e33591feeab95e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52067)

  **Форма вызова [`ma_spatializer_listener_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52067):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_cone(input_pListener input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52109) · [Адаптер LMX: audio.lm2:52058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52058)

  Источник: [miniaudio.h:5206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5206) · [Адаптер LMX: audio.lm2:52058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52058) · [miniaudio.h:52109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52109) · [Адаптер LMX: audio.lm2:52058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52058)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1628cb8c6c563102).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52080)

  **Форма вызова [`ma_spatializer_listener_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52080):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_direction(input_pListener input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:52157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52157) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  Источник: [miniaudio.h:5210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5210) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b27093219e747017).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L52119)

  **Форма вызова [`ma_spatializer_listener_set_enabled`](../../docs/core_catalog/bindings/audio.lm2#L52119):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_enabled(input_pListener input_isEnabled)
  ```

  **Реализация в заголовке:** [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52229) · [Адаптер LMX: audio.lm2:52112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52112)

  Источник: [miniaudio.h:5218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5218) · [Адаптер LMX: audio.lm2:52112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52112) · [miniaudio.h:52229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52229) · [Адаптер LMX: audio.lm2:52112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52112)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c68039c7186015b3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52089)

  **Форма вызова [`ma_spatializer_listener_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52089):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_position(input_pListener input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:52139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52139) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  Источник: [miniaudio.h:5208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5208) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4aaef29ef8c5ba8b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L52053)

  **Форма вызова [`ma_spatializer_listener_set_speed_of_sound`](../../docs/core_catalog/bindings/audio.lm2#L52053):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_speed_of_sound(input_pListener input_speedOfSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:52193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52193) · [Адаптер LMX: audio.lm2:52045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52045)

  Источник: [miniaudio.h:5214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5214) · [Адаптер LMX: audio.lm2:52045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52045) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:52045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52045)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_735dc062050d17cc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52098)

  **Форма вызова [`ma_spatializer_listener_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52098):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_velocity(input_pListener input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:52175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52175) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  Источник: [miniaudio.h:5212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5212) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e276859a4c8f0ccc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L52107)

  **Форма вызова [`ma_spatializer_listener_set_world_up`](../../docs/core_catalog/bindings/audio.lm2#L52107):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_set_world_up(input_pListener input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:52211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52211) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  Источник: [miniaudio.h:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5216) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:52071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52071)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9474cf2393becd86).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52132)

  **Форма вызова [`ma_spatializer_listener_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52132):**

  ```lm2
  audio\miniaudio\ma_spatializer_listener_uninit(input_pListener input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:52089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52089) · [Адаптер LMX: audio.lm2:52124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52124)

  Источник: [miniaudio.h:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5204) · [Адаптер LMX: audio.lm2:52124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52124) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:52124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52124)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6a1880f9cecc3f73).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-spatial"></a>
### Положение и пространственная обработка

| Аргументы | Назначение и использование |
| --- | --- |
| `pListener`, `pSpatializer` | Звук, группа, движок или объект пространственной обработки; `listenerIndex` выбирает слушателя движка. |
| `x`, `y`, `z` | Компоненты положения, направления или скорости в пространственной системе приложения. |
| `innerAngleInRadians`, `outerAngleInRadians`, `outerGain`, `pInnerAngleInRadians`, `pOuterAngleInRadians`, `pOuterGain` | Внутренний/внешний углы конуса в радианах и внешнее усиление; варианты с `p` получают эти значения. |
| `pFramesIn`, `pFramesOut`, `frameCount`, `channelsIn`, `channelsOut` | Вход/выход пространственной обработки, число PCM-кадров и каналов на каждой стороне. |
| `pRelativePos`, `pRelativeDir`, `pVolume` | `pRelativePos`/`pRelativeDir` получают положение и направление относительно слушателя; `pVolume` — текущее общее усиление. |
| `pConfig`, `pAllocationCallbacks`, `pHeap`, `pHeapSizeInBytes` | `pConfig` задаёт настройки. `pAllocationCallbacks` управляет выделением памяти; в вариантах с готовым heap размер сначала получают через `pHeapSizeInBytes`. |

- [`audio\ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42768)

  **Форма вызова [`ma_spatializer_config_init`](../../docs/core_catalog/bindings/audio.lm2#L42768):**

  ```lm2
  audio\miniaudio\ma_spatializer_config_init(input_channelsIn input_channelsOut)
  ```

  **Реализация в заголовке:** [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52250) · [Адаптер LMX: audio.lm2:42762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42762)

  Источник: [miniaudio.h:5244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5244) · [Адаптер LMX: audio.lm2:42762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42762) · [miniaudio.h:52250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52250) · [Адаптер LMX: audio.lm2:42762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-42762)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e8632896e86651b9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53907)

  **Форма вызова [`ma_spatializer_get_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L53907):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_attenuation_model(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52885) · [Адаптер LMX: audio.lm2:53901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53901)

  Источник: [miniaudio.h:5289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5289) · [Адаптер LMX: audio.lm2:53901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53901) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53901)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_82e1220098553ced).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46808)

  **Форма вызова [`ma_spatializer_get_cone`](../../docs/core_catalog/bindings/audio.lm2#L46808):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_cone(input_pSpatializer input_pInnerAngleInRadians input_pOuterAngleInRadians input_pOuterGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53013) · [Адаптер LMX: audio.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46799)

  Источник: [miniaudio.h:5303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5303) · [Адаптер LMX: audio.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46799) · [miniaudio.h:53013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53013) · [Адаптер LMX: audio.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46799)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_42e42171b9d81275).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53943)

  **Форма вызова [`ma_spatializer_get_direction`](../../docs/core_catalog/bindings/audio.lm2#L53943):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_direction(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:53095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53095) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937)

  Источник: [miniaudio.h:5311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5311) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ea7a5598c2636019).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53861)

  **Форма вызова [`ma_spatializer_get_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L53861):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_directional_attenuation_factor(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:53059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53059) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5307) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f7680dc46890c3bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53867)

  **Форма вызова [`ma_spatializer_get_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L53867):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_doppler_factor(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:53041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53041) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5305) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_68463ec0b9f10c57).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46703)

  **Форма вызова [`ma_spatializer_get_heap_size`](../../docs/core_catalog/bindings/audio.lm2#L46703):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_heap_size(input_pConfig input_pHeapSizeInBytes)
  ```

  <a id="worked-capi_b9d51b47c6d6f568"></a>
  **Пример на LMX · `ma_spatializer_get_heap_size`**

  Разместим один монофонический источник между левым и правым каналами. Перед созданием пространственного обработчика проверим запас 256 байтов.

  ```lm2
  PlaceSound:
      const: @audio\miniaudio\ma_spatializer_config: monoToStereo
      return: int
      run:
          size_t: bytes := 0
          audio\miniaudio\ma_result: status := audio\miniaudio\ma_spatializer_get_heap_size(monoToStereo, @bytes)
          if: status != 0
              return: 0
          return: bytes <= 256
  ```

  Память рассчитывается для выбранного сочетания одного входа и двух выходов.

  **Реализация в заголовке:** [miniaudio.h:52352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52352) · [Адаптер LMX: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46694)

  Источник: [miniaudio.h:5279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5279) · [Адаптер LMX: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46694) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5242) · [Адаптер LMX: audio.lm2:46694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46694)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b9d51b47c6d6f568).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53927)

  **Форма вызова [`ma_spatializer_get_input_channels`](../../docs/core_catalog/bindings/audio.lm2#L53927):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_input_channels(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52858) · [Адаптер LMX: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53921)

  Источник: [miniaudio.h:5286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5286) · [Адаптер LMX: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53921) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53921)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e6fe9642584220d3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46794)

  **Форма вызова [`ma_spatializer_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L46794):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_master_volume(input_pSpatializer input_pVolume)
  ```

  **Реализация в заголовке:** [miniaudio.h:52849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52849) · [Адаптер LMX: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46786)

  Источник: [miniaudio.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5285) · [Адаптер LMX: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46786) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:46786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46786)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a1dfde1e6d7ab78e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53873)

  **Форма вызова [`ma_spatializer_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L53873):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_distance(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52993) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5301) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b9c8b96516f57451).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53879)

  **Форма вызова [`ma_spatializer_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L53879):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_max_gain(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52957) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5297) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_71747e08d7747322).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53885)

  **Форма вызова [`ma_spatializer_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L53885):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_distance(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52975) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5299) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_192fc6c2bb762317).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53891)

  **Форма вызова [`ma_spatializer_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L53891):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_min_gain(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52939) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5295) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_fac289ca702cb28a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53933)

  **Форма вызова [`ma_spatializer_get_output_channels`](../../docs/core_catalog/bindings/audio.lm2#L53933):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_output_channels(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52867) · [Адаптер LMX: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53921)

  Источник: [miniaudio.h:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5287) · [Адаптер LMX: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53921) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53921)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_358e3ed249959666).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53949)

  **Форма вызова [`ma_spatializer_get_position`](../../docs/core_catalog/bindings/audio.lm2#L53949):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_position(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:53077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53077) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937)

  Источник: [miniaudio.h:5309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5309) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e95ef7544289afcd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53917)

  **Форма вызова [`ma_spatializer_get_positioning`](../../docs/core_catalog/bindings/audio.lm2#L53917):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_positioning(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52903) · [Адаптер LMX: audio.lm2:53911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53911)

  Источник: [miniaudio.h:5291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5291) · [Адаптер LMX: audio.lm2:53911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53911) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53911)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2f366b600d790563).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46781)

  **Форма вызова [`ma_spatializer_get_relative_position_and_direction`](../../docs/core_catalog/bindings/audio.lm2#L46781):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_relative_position_and_direction(input_pSpatializer input_pListener input_pRelativePos input_pRelativeDir)
  ```

  **Реализация в заголовке:** [miniaudio.h:53122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53122) · [Адаптер LMX: audio.lm2:46770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46770)

  Источник: [miniaudio.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5314) · [Адаптер LMX: audio.lm2:46770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46770) · [miniaudio.h:5199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5199) · [Адаптер LMX: audio.lm2:46770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46770)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_09a4343e6e7fa083).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53897)

  **Форма вызова [`ma_spatializer_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L53897):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_rolloff(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52921) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  Источник: [miniaudio.h:5293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5293) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53855)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_69d4e13c583315b2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53955)

  **Форма вызова [`ma_spatializer_get_velocity`](../../docs/core_catalog/bindings/audio.lm2#L53955):**

  ```lm2
  audio\miniaudio\ma_spatializer_get_velocity(input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:53113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53113) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937)

  Источник: [miniaudio.h:5313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5313) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:53937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-53937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6e95a2e5b73334fe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46689)

  **Форма вызова [`ma_spatializer_init`](../../docs/core_catalog/bindings/audio.lm2#L46689):**

  ```lm2
  audio\miniaudio\ma_spatializer_init(input_pConfig input_pAllocationCallbacks input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52446) · [Адаптер LMX: audio.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46677)

  Источник: [miniaudio.h:5281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5281) · [Адаптер LMX: audio.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46677) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:46677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46677)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c73b84bb907b2a3a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46672)

  **Форма вызова [`ma_spatializer_init_preallocated`](../../docs/core_catalog/bindings/audio.lm2#L46672):**

  ```lm2
  audio\miniaudio\ma_spatializer_init_preallocated(input_pConfig input_pHeap input_pSpatializer)
  ```

  **Реализация в заголовке:** [miniaudio.h:52374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52374) · [Адаптер LMX: audio.lm2:46660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46660)

  Источник: [miniaudio.h:5280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5280) · [Адаптер LMX: audio.lm2:46660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46660) · [miniaudio.h:5242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5242) · [Адаптер LMX: audio.lm2:46660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-46660)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c87aa88681bf0848).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52192)

  **Форма вызова [`ma_spatializer_process_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L52192):**

  ```lm2
  audio\miniaudio\ma_spatializer_process_pcm_frames(input_pSpatializer input_pListener input_pFramesOut input_pFramesIn input_frameCount)
  ```

  **Реализация в заголовке:** [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52534) · [Адаптер LMX: audio.lm2:52175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52175)

  Источник: [miniaudio.h:5283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5283) · [Адаптер LMX: audio.lm2:52175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52175) · [miniaudio.h:52534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52534) · [Адаптер LMX: audio.lm2:52175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52175)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9b91a456fe125378).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L52144)

  **Форма вызова [`ma_spatializer_set_attenuation_model`](../../docs/core_catalog/bindings/audio.lm2#L52144):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_attenuation_model(input_pSpatializer input_attenuationModel)
  ```

  **Реализация в заголовке:** [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52876) · [Адаптер LMX: audio.lm2:52137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52137)

  Источник: [miniaudio.h:5288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5288) · [Адаптер LMX: audio.lm2:52137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52137) · [miniaudio.h:52876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52876) · [Адаптер LMX: audio.lm2:52137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52137)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7a554a67d51ccb2b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52009)

  **Форма вызова [`ma_spatializer_set_cone`](../../docs/core_catalog/bindings/audio.lm2#L52009):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_cone(input_pSpatializer input_innerAngleInRadians input_outerAngleInRadians input_outerGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53002) · [Адаптер LMX: audio.lm2:52000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52000)

  Источник: [miniaudio.h:5302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5302) · [Адаптер LMX: audio.lm2:52000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52000) · [miniaudio.h:53002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53002) · [Адаптер LMX: audio.lm2:52000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52000)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e295d892de072637).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52022)

  **Форма вызова [`ma_spatializer_set_direction`](../../docs/core_catalog/bindings/audio.lm2#L52022):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_direction(input_pSpatializer input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:53086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53086) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013)

  Источник: [miniaudio.h:5310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5310) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_606de4b19c90b35a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51916)

  **Форма вызова [`ma_spatializer_set_directional_attenuation_factor`](../../docs/core_catalog/bindings/audio.lm2#L51916):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_directional_attenuation_factor(input_pSpatializer input_directionalAttenuationFactor)
  ```

  **Реализация в заголовке:** [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53050) · [Адаптер LMX: audio.lm2:51909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51909)

  Источник: [miniaudio.h:5306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5306) · [Адаптер LMX: audio.lm2:51909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51909) · [miniaudio.h:53050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53050) · [Адаптер LMX: audio.lm2:51909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51909)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_775ec5c62b2923e7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51927)

  **Форма вызова [`ma_spatializer_set_doppler_factor`](../../docs/core_catalog/bindings/audio.lm2#L51927):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_doppler_factor(input_pSpatializer input_dopplerFactor)
  ```

  **Реализация в заголовке:** [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53032) · [Адаптер LMX: audio.lm2:51920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51920)

  Источник: [miniaudio.h:5304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5304) · [Адаптер LMX: audio.lm2:51920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51920) · [miniaudio.h:53032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53032) · [Адаптер LMX: audio.lm2:51920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51920)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_888f654ae1ef9818).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51995)

  **Форма вызова [`ma_spatializer_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L51995):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_master_volume(input_pSpatializer input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:52840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52840) · [Адаптер LMX: audio.lm2:51986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51986)

  Источник: [miniaudio.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5284) · [Адаптер LMX: audio.lm2:51986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51986) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:51986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51986)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5a0c7284301dab4e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51938)

  **Форма вызова [`ma_spatializer_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L51938):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_distance(input_pSpatializer input_maxDistance)
  ```

  **Реализация в заголовке:** [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52984) · [Адаптер LMX: audio.lm2:51931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51931)

  Источник: [miniaudio.h:5300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5300) · [Адаптер LMX: audio.lm2:51931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51931) · [miniaudio.h:52984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52984) · [Адаптер LMX: audio.lm2:51931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51931)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ecfbe209202cea1b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51949)

  **Форма вызова [`ma_spatializer_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L51949):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_max_gain(input_pSpatializer input_maxGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52948) · [Адаптер LMX: audio.lm2:51942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51942)

  Источник: [miniaudio.h:5296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5296) · [Адаптер LMX: audio.lm2:51942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51942) · [miniaudio.h:52948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52948) · [Адаптер LMX: audio.lm2:51942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51942)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_84f3f9c0f04c2c28).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51960)

  **Форма вызова [`ma_spatializer_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L51960):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_distance(input_pSpatializer input_minDistance)
  ```

  **Реализация в заголовке:** [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52966) · [Адаптер LMX: audio.lm2:51953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51953)

  Источник: [miniaudio.h:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5298) · [Адаптер LMX: audio.lm2:51953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51953) · [miniaudio.h:52966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52966) · [Адаптер LMX: audio.lm2:51953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51953)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9b9afce00dc5df06).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51971)

  **Форма вызова [`ma_spatializer_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L51971):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_min_gain(input_pSpatializer input_minGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52930) · [Адаптер LMX: audio.lm2:51964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51964)

  Источник: [miniaudio.h:5294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5294) · [Адаптер LMX: audio.lm2:51964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51964) · [miniaudio.h:52930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52930) · [Адаптер LMX: audio.lm2:51964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51964)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ae8d46e9ffdecd32).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52031)

  **Форма вызова [`ma_spatializer_set_position`](../../docs/core_catalog/bindings/audio.lm2#L52031):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_position(input_pSpatializer input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:53068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53068) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013)

  Источник: [miniaudio.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5308) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_001e7b913ab0ac2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L52157)

  **Форма вызова [`ma_spatializer_set_positioning`](../../docs/core_catalog/bindings/audio.lm2#L52157):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_positioning(input_pSpatializer input_positioning)
  ```

  **Реализация в заголовке:** [miniaudio.h:52894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52894) · [Адаптер LMX: audio.lm2:52149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52149)

  Источник: [miniaudio.h:5290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5290) · [Адаптер LMX: audio.lm2:52149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52149) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:52149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52149)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_77d6b4c5bb2e7c4f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51982)

  **Форма вызова [`ma_spatializer_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L51982):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_rolloff(input_pSpatializer input_rolloff)
  ```

  **Реализация в заголовке:** [miniaudio.h:52912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52912) · [Адаптер LMX: audio.lm2:51975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51975)

  Источник: [miniaudio.h:5292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5292) · [Адаптер LMX: audio.lm2:51975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51975) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:51975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51975)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f1994acc51bdcbba).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52040)

  **Форма вызова [`ma_spatializer_set_velocity`](../../docs/core_catalog/bindings/audio.lm2#L52040):**

  ```lm2
  audio\miniaudio\ma_spatializer_set_velocity(input_pSpatializer input_x input_y input_z)
  ```

  **Реализация в заголовке:** [miniaudio.h:53104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-53104) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013)

  Источник: [miniaudio.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5312) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013) · [miniaudio.h:5277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5277) · [Адаптер LMX: audio.lm2:52013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52013)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2288b7ede4691ce0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52170)

  **Форма вызова [`ma_spatializer_uninit`](../../docs/core_catalog/bindings/audio.lm2#L52170):**

  ```lm2
  audio\miniaudio\ma_spatializer_uninit(input_pSpatializer input_pAllocationCallbacks)
  ```

  **Реализация в заголовке:** [miniaudio.h:52477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-52477) · [Адаптер LMX: audio.lm2:52162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52162)

  Источник: [miniaudio.h:5282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-5282) · [Адаптер LMX: audio.lm2:52162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52162) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-4379) · [Адаптер LMX: audio.lm2:52162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-52162)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e7b51af7f515e623).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)
