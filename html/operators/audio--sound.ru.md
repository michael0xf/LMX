# Воспроизведение и управление звуком

Воспроизведение и управление звуком — библиотеки cute_sound и miniaudio.

[Все группы операторов](../operators.ru.md) · [Звук](audio.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `audio`.

Объект звука связывает источник с воспроизведением. После загрузки можно задать громкость, повторение и позицию, запустить звук и менять параметры во время проигрывания. Затухание и отложенный запуск используют время движка или PCM-кадры выбранного интерфейса.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_sound | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L884) | Загрузка звуковых источников, воспроизведение и микширование через объекты движка. |
| miniaudio | [Справка](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/audio.lm2#L39573) | Создание аудиоустройств и обработка PCM с явным владением. |

<a id="purpose-sound"></a>
## Воспроизведение и управление звуком

| Аргументы | Назначение и использование |
| --- | --- |
| `pSound`, `pGroup`, `sound`, `audio`, `pEngine` | Воспроизводимый звук, группа или загруженные данные и движок, которому принадлежит звук. |
| `volume_0_to_1`, `pitch` | Линейная громкость cute_sound и множитель высоты тона/скорости воспроизведения. |
| `volumeBeg`, `volumeEnd` | Начальная и конечная линейная громкость перехода; −1 в miniaudio выбирает текущую громкость. |
| `fadeLengthInFrames`, `absoluteGlobalTimeInFrames`, `pCursor`, `pLength` | Длительность/момент и позиции, выраженные в PCM-кадрах. |
| `fadeLengthInMilliseconds`, `absoluteGlobalTimeInMilliseconds` | Длительность перехода или момент начала в миллисекундах. |
| `fade_in_time`, `fade_out_time`, `time_in_seconds` | Времена cute_sound задаются в секундах. |
| `flags`, `pFilePath`, `pDataSource`, `pConfig` | Режим создания звука, файл/источник и настройки. |

- [`audio\cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1306)

  **Форма вызова [`cs_get_channel_count`](../../docs/core_catalog/bindings/audio.lm2#L1306):**

  ```lm2
  audio\cute_sound\cs_get_channel_count(input_audio)
  ```

  **Реализация в заголовке:** [cute_sound.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1748) · [Адаптер LMX: audio.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1300)

  Источник: [cute_sound.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-272) · [Адаптер LMX: audio.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1300)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_148441c4effa8003).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Стереофония](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B5%D1%80%D0%B5%D0%BE%D1%84%D0%BE%D0%BD%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_context_ptr`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_a8e5ffa270ef66d6)

  Иногда полезно для махинаций с динамическими библиотеками.

  **Форма вызова `cs_get_context_ptr`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1506) · [Описание LMX: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-72)

  Источник: [cute_sound.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-215) · [Описание LMX: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-72) · [cute_sound.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-218) · [Описание LMX: bundles_extra_cute_sound.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-72)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_a8e5ffa270ef66d6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_global_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_47bce27fc57079dd)

  **Форма вызова `cs_get_global_context`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2418) · [Описание LMX: bundles_extra_cute_sound.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-73)

  Источник: [cute_sound.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-344) · [Описание LMX: bundles_extra_cute_sound.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_47bce27fc57079dd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_global_user_allocator_context`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_b2c2a06f20113d85)

  **Форма вызова `cs_get_global_user_allocator_context`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2428) · [Описание LMX: bundles_extra_cute_sound.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-74)

  Источник: [cute_sound.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-347) · [Описание LMX: bundles_extra_cute_sound.lmx:74](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-74)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_b2c2a06f20113d85).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1312)

  **Форма вызова [`cs_get_sample_count`](../../docs/core_catalog/bindings/audio.lm2#L1312):**

  ```lm2
  audio\cute_sound\cs_get_sample_count(input_audio)
  ```

  **Реализация в заголовке:** [cute_sound.h:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1743) · [Адаптер LMX: audio.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1300)

  Источник: [cute_sound.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-271) · [Адаптер LMX: audio.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1300)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_ea9c8edf52ca843e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1318)

  **Форма вызова [`cs_get_sample_rate`](../../docs/core_catalog/bindings/audio.lm2#L1318):**

  ```lm2
  audio\cute_sound\cs_get_sample_rate(input_audio)
  ```

  **Реализация в заголовке:** [cute_sound.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1738) · [Адаптер LMX: audio.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1300)

  Источник: [cute_sound.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-270) · [Адаптер LMX: audio.lm2:1300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1300)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_702e3d9a649549bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1218)

  **Форма вызова [`cs_music_crossfade`](../../docs/core_catalog/bindings/audio.lm2#L1218):**

  ```lm2
  audio\cute_sound\cs_music_crossfade(input_audio input_cross_fade_time)
  ```

  **Реализация в заголовке:** [cute_sound.h:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2170) · [Адаптер LMX: audio.lm2:1211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1211)

  Источник: [cute_sound.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-285) · [Адаптер LMX: audio.lm2:1211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1211)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_3d2529c4d22f8de7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_get_time`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_e48951ff974beadc)

  **Форма вызова `cs_music_get_time`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2241) · [Описание LMX: bundles_extra_cute_sound.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-131)

  Источник: [cute_sound.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-286) · [Описание LMX: bundles_extra_cute_sound.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-131)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_e48951ff974beadc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_pause`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_7dc688770ee49b7b)

  **Форма вызова `cs_music_pause`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2075) · [Описание LMX: bundles_extra_cute_sound.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-132)

  Источник: [cute_sound.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-279) · [Описание LMX: bundles_extra_cute_sound.lmx:132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-132)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_7dc688770ee49b7b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1228)

  **Форма вызова [`cs_music_play`](../../docs/core_catalog/bindings/audio.lm2#L1228):**

  ```lm2
  audio\cute_sound\cs_music_play(input_audio input_fade_in_time)
  ```

  **Реализация в заголовке:** [cute_sound.h:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1965) · [Адаптер LMX: audio.lm2:1222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1222)

  Источник: [cute_sound.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-277) · [Адаптер LMX: audio.lm2:1222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1222)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_1cadecee0587ccb2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_resume`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_3ea1f11521777fe6)

  **Форма вызова `cs_music_resume`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2085) · [Описание LMX: bundles_extra_cute_sound.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-134)

  Источник: [cute_sound.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-280) · [Описание LMX: bundles_extra_cute_sound.lmx:134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-134)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_3ea1f11521777fe6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L1270)

  **Форма вызова [`cs_music_set_loop`](../../docs/core_catalog/bindings/audio.lm2#L1270):**

  ```lm2
  audio\cute_sound\cs_music_set_loop(input_true_to_loop)
  ```

  **Реализация в заголовке:** [cute_sound.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2068) · [Адаптер LMX: audio.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1266)

  Источник: [cute_sound.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-283) · [Адаптер LMX: audio.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1266)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_89962fa106e38188).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1011)

  **Форма вызова [`cs_music_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1011):**

  ```lm2
  audio\cute_sound\cs_music_set_pitch(input_pitch)
  ```

  **Реализация в заголовке:** [cute_sound.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2061) · [Адаптер LMX: audio.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1007)

  Источник: [cute_sound.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-282) · [Адаптер LMX: audio.lm2:1007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1007)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_a56a5c3298250b45).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L977)

  **Форма вызова [`cs_music_set_time`](../../docs/core_catalog/bindings/audio.lm2#L977):**

  ```lm2
  audio\cute_sound\cs_music_set_time(input_time_in_seconds)
  ```

  **Реализация в заголовке:** [cute_sound.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2247) · [Адаптер LMX: audio.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-972)

  Источник: [cute_sound.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-287) · [Адаптер LMX: audio.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-972)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_eedff240b515718a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1019)

  **Форма вызова [`cs_music_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1019):**

  ```lm2
  audio\cute_sound\cs_music_set_volume(input_volume_0_to_1)
  ```

  **Реализация в заголовке:** [cute_sound.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2053) · [Адаптер LMX: audio.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1015)

  Источник: [cute_sound.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-281) · [Адаптер LMX: audio.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1015)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_503d3bc3f195349f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L995)

  **Форма вызова [`cs_music_stop`](../../docs/core_catalog/bindings/audio.lm2#L995):**

  ```lm2
  audio\cute_sound\cs_music_stop(input_fade_out_time)
  ```

  **Реализация в заголовке:** [cute_sound.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1985) · [Адаптер LMX: audio.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-991)

  Источник: [cute_sound.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-278) · [Адаптер LMX: audio.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-991)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_7c97e9ac89f1961f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1240)

  **Форма вызова [`cs_music_switch_to`](../../docs/core_catalog/bindings/audio.lm2#L1240):**

  ```lm2
  audio\cute_sound\cs_music_switch_to(input_audio input_fade_out_time input_fade_in_time)
  ```

  **Реализация в заголовке:** [cute_sound.h:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2093) · [Адаптер LMX: audio.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1233)

  Источник: [cute_sound.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-284) · [Адаптер LMX: audio.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1233)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_33b3852c63e40e93).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1206)

  **Форма вызова [`cs_play_sound`](../../docs/core_catalog/bindings/audio.lm2#L1206):**

  ```lm2
  audio\cute_sound\cs_play_sound(input_audio input_params)
  ```

  **Реализация в заголовке:** [cute_sound.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2276) · [Адаптер LMX: audio.lm2:1198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1198)

  Источник: [cute_sound.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-307) · [Адаптер LMX: audio.lm2:1198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1198)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_08bac8d509749d6c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1287)

  **Форма вызова [`cs_set_context_ptr`](../../docs/core_catalog/bindings/audio.lm2#L1287):**

  ```lm2
  audio\cute_sound\cs_set_context_ptr(input_ctx)
  ```

  **Реализация в заголовке:** [cute_sound.h:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1511) · [Адаптер LMX: audio.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1283)

  Источник: [cute_sound.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-219) · [Адаптер LMX: audio.lm2:1283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1283)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_a6eb0537847c77f5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1279)

  **Форма вызова [`cs_set_global_context`](../../docs/core_catalog/bindings/audio.lm2#L1279):**

  ```lm2
  audio\cute_sound\cs_set_global_context(input_context)
  ```

  **Реализация в заголовке:** [cute_sound.h:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2423) · [Адаптер LMX: audio.lm2:1275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1275)

  Источник: [cute_sound.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-345) · [Адаптер LMX: audio.lm2:1275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1275)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_ffdbbd59267083d8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L1262)

  **Форма вызова [`cs_set_global_pause`](../../docs/core_catalog/bindings/audio.lm2#L1262):**

  ```lm2
  audio\cute_sound\cs_set_global_pause(input_true_for_paused)
  ```

  **Реализация в заголовке:** [cute_sound.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1167) · [Адаптер LMX: audio.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1258)

  Источник: [cute_sound.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-213) · [Адаптер LMX: audio.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1258)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_0c9293dc712899c5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1295)

  **Форма вызова [`cs_set_global_user_allocator_context`](../../docs/core_catalog/bindings/audio.lm2#L1295):**

  ```lm2
  audio\cute_sound\cs_set_global_user_allocator_context(input_user_allocator_context)
  ```

  **Реализация в заголовке:** [cute_sound.h:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2433) · [Адаптер LMX: audio.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1291)

  Источник: [cute_sound.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-348) · [Адаптер LMX: audio.lm2:1291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1291)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_a412059b43d1819c).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1024)

  **Форма вызова [`cs_set_global_volume`](../../docs/core_catalog/bindings/audio.lm2#L1024):**

  ```lm2
  audio\cute_sound\cs_set_global_volume(input_volume_0_to_1)
  ```

  **Реализация в заголовке:** [cute_sound.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-1154) · [Адаптер LMX: audio.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1015)

  Источник: [cute_sound.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-211) · [Адаптер LMX: audio.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1015)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_a85adf3c5a826d5f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1029)

  **Форма вызова [`cs_set_playing_sounds_volume`](../../docs/core_catalog/bindings/audio.lm2#L1029):**

  ```lm2
  audio\cute_sound\cs_set_playing_sounds_volume(input_volume_0_to_1)
  ```

  **Реализация в заголовке:** [cute_sound.h:2400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2400) · [Адаптер LMX: audio.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1015)

  Источник: [cute_sound.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-338) · [Адаптер LMX: audio.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1015)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_957767f60272f4ab).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L946)

  **Форма вызова [`cs_sound_get_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L946):**

  ```lm2
  audio\cute_sound\cs_sound_get_is_looped(input_sound)
  ```

  **Реализация в заголовке:** [cute_sound.h:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2309) · [Адаптер LMX: audio.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-940)

  Источник: [cute_sound.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-325) · [Адаптер LMX: audio.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-940)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_dd47d890ba72d688).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L952)

  **Форма вызова [`cs_sound_get_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L952):**

  ```lm2
  audio\cute_sound\cs_sound_get_is_paused(input_sound)
  ```

  **Реализация в заголовке:** [cute_sound.h:2302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2302) · [Адаптер LMX: audio.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-940)

  Источник: [cute_sound.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-324) · [Адаптер LMX: audio.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-940)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_7b5137610f41bcf7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L930)

  **Форма вызова [`cs_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L930):**

  ```lm2
  audio\cute_sound\cs_sound_get_pitch(input_sound)
  ```

  <a id="worked-capi_36985fb4bc066506"></a>
  **Пример на LMX · `cs_sound_get_pitch`**

  Измерим отклонение результата `cs_sound_get_pitch` от опорного значения `reference`.

  ```lm2
  float:
      observed := audio\cute_sound\cs_sound_get_pitch(sound)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [cute_sound.h:2323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2323) · [Адаптер LMX: audio.lm2:918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-918)

  Источник: [cute_sound.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-327) · [Адаптер LMX: audio.lm2:918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-918)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_36985fb4bc066506).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L914)

  **Форма вызова [`cs_sound_get_time`](../../docs/core_catalog/bindings/audio.lm2#L914):**

  ```lm2
  audio\cute_sound\cs_sound_get_time(input_sound)
  ```

  **Реализация в заголовке:** [cute_sound.h:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2337) · [Адаптер LMX: audio.lm2:908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-908)

  Источник: [cute_sound.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-329) · [Адаптер LMX: audio.lm2:908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-908)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_6ba9e60f3882ef6f).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L936)

  **Форма вызова [`cs_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L936):**

  ```lm2
  audio\cute_sound\cs_sound_get_volume(input_sound)
  ```

  **Реализация в заголовке:** [cute_sound.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2316) · [Адаптер LMX: audio.lm2:918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-918)

  Источник: [cute_sound.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-326) · [Адаптер LMX: audio.lm2:918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-918)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_243b8a34509b5493).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L958)

  **Форма вызова [`cs_sound_is_active`](../../docs/core_catalog/bindings/audio.lm2#L958):**

  ```lm2
  audio\cute_sound\cs_sound_is_active(input_sound)
  ```

  **Реализация в заголовке:** [cute_sound.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2295) · [Адаптер LMX: audio.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-940)

  Источник: [cute_sound.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-323) · [Адаптер LMX: audio.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-940)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_767e52337702525b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_params_default`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_c6f877a128719520)

  **Форма вызова `cs_sound_params_default`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2259) · [Описание LMX: bundles_extra_cute_sound.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-176)

  Источник: [cute_sound.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-305) · [Описание LMX: bundles_extra_cute_sound.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-176)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_c6f877a128719520).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1157)

  **Форма вызова [`cs_sound_set_is_looped`](../../docs/core_catalog/bindings/audio.lm2#L1157):**

  ```lm2
  audio\cute_sound\cs_sound_set_is_looped(input_sound input_true_for_looped)
  ```

  **Реализация в заголовке:** [cute_sound.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2351) · [Адаптер LMX: audio.lm2:1150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1150)

  Источник: [cute_sound.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-331) · [Адаптер LMX: audio.lm2:1150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1150)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_114943e2bcdfc1df).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1168)

  **Форма вызова [`cs_sound_set_is_paused`](../../docs/core_catalog/bindings/audio.lm2#L1168):**

  ```lm2
  audio\cute_sound\cs_sound_set_is_paused(input_sound input_true_for_paused)
  ```

  **Реализация в заголовке:** [cute_sound.h:2344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2344) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161)

  Источник: [cute_sound.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-330) · [Адаптер LMX: audio.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1161)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_4f684c4067c483db).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1134)

  **Форма вызова [`cs_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L1134):**

  ```lm2
  audio\cute_sound\cs_sound_set_pitch(input_sound input_pitch)
  ```

  **Реализация в заголовке:** [cute_sound.h:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2366) · [Адаптер LMX: audio.lm2:1127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1127)

  Источник: [cute_sound.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-334) · [Адаптер LMX: audio.lm2:1127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1127)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_4fb33356b7fd8cd7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1111)

  **Форма вызова [`cs_sound_set_time`](../../docs/core_catalog/bindings/audio.lm2#L1111):**

  ```lm2
  audio\cute_sound\cs_sound_set_time(input_sound input_time_in_seconds)
  ```

  **Реализация в заголовке:** [cute_sound.h:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2383) · [Адаптер LMX: audio.lm2:1103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1103)

  Источник: [cute_sound.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-335) · [Адаптер LMX: audio.lm2:1103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1103)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_2fcbd5f51cd3a7be).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1145)

  **Форма вызова [`cs_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L1145):**

  ```lm2
  audio\cute_sound\cs_sound_set_volume(input_sound input_volume_0_to_1)
  ```

  **Реализация в заголовке:** [cute_sound.h:2358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2358) · [Адаптер LMX: audio.lm2:1138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1138)

  Источник: [cute_sound.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-332) · [Адаптер LMX: audio.lm2:1138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-1138)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_073e430a0248fa8b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L967)

  **Форма вызова [`cs_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L967):**

  ```lm2
  audio\cute_sound\cs_sound_stop(input_sound)
  ```

  **Реализация в заголовке:** [cute_sound.h:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2393) · [Адаптер LMX: audio.lm2:962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-962)

  Источник: [cute_sound.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-336) · [Адаптер LMX: audio.lm2:962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-962)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_327f4aca1e1e9295).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\cs_stop_all_playing_sounds`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.md#method-capi_5a40d38de1f7933b)

  **Форма вызова `cs_stop_all_playing_sounds`:** Объявление f() в C99 не задаёт требования к argument

  **Реализация в заголовке:** [cute_sound.h:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-2406) · [Описание LMX: bundles_extra_cute_sound.lmx:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-184)

  Источник: [cute_sound.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sound.h&lang=ru#line-339) · [Описание LMX: bundles_extra_cute_sound.lmx:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sound.lmx&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_5a40d38de1f7933b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: cute_sound](https://github.com/RandyGaul/cute_headers)

- [`audio\ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L50421)

  **Форма вызова [`ma_sound_at_end`](../../docs/core_catalog/bindings/audio.lm2#L50421):**

  ```lm2
  audio\miniaudio\ma_sound_at_end(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79685) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415)

  Источник: [miniaudio.h:11480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11480) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9aeacaf20ba9a221).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49722)

  Устарело. Будет удалено в версии 0.12. Вместо этого используйте ma_sound_config_2().

  **Форма вызова [`ma_sound_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49722):**

  ```lm2
  audio\miniaudio\ma_sound_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:77677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-77677) · [Адаптер LMX: audio.lm2:49716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49716)

  Источник: [miniaudio.h:11254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11254) · [Адаптер LMX: audio.lm2:49716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49716)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_27356147bc1c28a8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51179)

  Будет переименован в ma_sound_config_init() в версии 0.12.

  **Форма вызова [`ma_sound_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51179):**

  ```lm2
  audio\miniaudio\ma_sound_config_init_2(input_pEngine)
  ```

  **Реализация в заголовке:** [miniaudio.h:77682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-77682) · [Адаптер LMX: audio.lm2:51172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51172)

  Источник: [miniaudio.h:11255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11255) · [Адаптер LMX: audio.lm2:51172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51172) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:51172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51172)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d8ad374bdbc6dd2c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L50341)

  **Форма вызова [`ma_sound_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L50341):**

  ```lm2
  audio\miniaudio\ma_sound_get_current_fade_volume(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79553) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11468) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9603216883749edd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43507)

  **Форма вызова [`ma_sound_get_cursor_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43507):**

  ```lm2
  audio\miniaudio\ma_sound_get_cursor_in_pcm_frames(input_pSound input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:79770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79770) · [Адаптер LMX: audio.lm2:43499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43499)

  Источник: [miniaudio.h:11484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11484) · [Адаптер LMX: audio.lm2:43499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43499) · [miniaudio.h:79770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79770) · [Адаптер LMX: audio.lm2:43499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43499)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d3cda8ec02e04e1d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43448)

  **Форма вызова [`ma_sound_get_cursor_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43448):**

  ```lm2
  audio\miniaudio\ma_sound_get_cursor_in_seconds(input_pSound input_pCursor)
  ```

  **Реализация в заголовке:** [miniaudio.h:79806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79806) · [Адаптер LMX: audio.lm2:43440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43440)

  Источник: [miniaudio.h:11486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11486) · [Адаптер LMX: audio.lm2:43440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43440) · [miniaudio.h:79806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79806) · [Адаптер LMX: audio.lm2:43440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43440)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a3a08918239b3530).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L43494)

  **Форма вызова [`ma_sound_get_data_format`](../../docs/core_catalog/bindings/audio.lm2#L43494):**

  ```lm2
  audio\miniaudio\ma_sound_get_data_format(input_pSound input_pFormat input_pChannels input_pSampleRate input_pChannelMap input_channelMapCap)
  ```

  **Реализация в заголовке:** [miniaudio.h:79737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79737) · [Адаптер LMX: audio.lm2:43479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43479)

  Источник: [miniaudio.h:11483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11483) · [Адаптер LMX: audio.lm2:43479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43479) · [miniaudio.h:79737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79737) · [Адаптер LMX: audio.lm2:43479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b950c1b9502a97e6).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L50529)

  **Форма вызова [`ma_sound_get_data_source`](../../docs/core_catalog/bindings/audio.lm2#L50529):**

  ```lm2
  audio\miniaudio\ma_sound_get_data_source(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79011) · [Адаптер LMX: audio.lm2:50523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50523)

  Источник: [miniaudio.h:11415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11415) · [Адаптер LMX: audio.lm2:50523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50523) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50523)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_bede18787314ecd6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50539)

  **Форма вызова [`ma_sound_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50539):**

  ```lm2
  audio\miniaudio\ma_sound_get_engine(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79002) · [Адаптер LMX: audio.lm2:50533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50533)

  Источник: [miniaudio.h:11414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11414) · [Адаптер LMX: audio.lm2:50533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50533) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50533)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b9a5448b26d38139).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43519)

  **Форма вызова [`ma_sound_get_length_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L43519):**

  ```lm2
  audio\miniaudio\ma_sound_get_length_in_pcm_frames(input_pSound input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:79792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79792) · [Адаптер LMX: audio.lm2:43511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43511)

  Источник: [miniaudio.h:11485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11485) · [Адаптер LMX: audio.lm2:43511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43511) · [miniaudio.h:79792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79792) · [Адаптер LMX: audio.lm2:43511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43511)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b370bd14a8db03d1).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43460)

  **Форма вызова [`ma_sound_get_length_in_seconds`](../../docs/core_catalog/bindings/audio.lm2#L43460):**

  ```lm2
  audio\miniaudio\ma_sound_get_length_in_seconds(input_pSound input_pLength)
  ```

  **Реализация в заголовке:** [miniaudio.h:79832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79832) · [Адаптер LMX: audio.lm2:43452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43452)

  Источник: [miniaudio.h:11487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11487) · [Адаптер LMX: audio.lm2:43452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43452) · [miniaudio.h:79832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79832) · [Адаптер LMX: audio.lm2:43452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-43452)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_96dc4109f9300c06).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50359)

  **Форма вызова [`ma_sound_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50359):**

  ```lm2
  audio\miniaudio\ma_sound_get_max_distance(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79429) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11457) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_456d49ed3abff35e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50365)

  **Форма вызова [`ma_sound_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50365):**

  ```lm2
  audio\miniaudio\ma_sound_get_max_gain(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79393) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11453) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_756abb593e3f25c8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50371)

  **Форма вызова [`ma_sound_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50371):**

  ```lm2
  audio\miniaudio\ma_sound_get_min_distance(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79411) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11455) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c138b8f7098e6218).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50377)

  **Форма вызова [`ma_sound_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50377):**

  ```lm2
  audio\miniaudio\ma_sound_get_min_gain(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79375) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11451) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7fe942a0b2582d40).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50389)

  **Форма вызова [`ma_sound_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50389):**

  ```lm2
  audio\miniaudio\ma_sound_get_pitch(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79177) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11431) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_27c7bf0c4f54eb2a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50395)

  **Форма вызова [`ma_sound_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50395):**

  ```lm2
  audio\miniaudio\ma_sound_get_rolloff(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79357) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11449) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9b1cf762573a2e1d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L50485)

  **Форма вызова [`ma_sound_get_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L50485):**

  ```lm2
  audio\miniaudio\ma_sound_get_time_in_milliseconds(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79646) · [Адаптер LMX: audio.lm2:50479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50479)

  Источник: [miniaudio.h:11477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11477) · [Адаптер LMX: audio.lm2:50479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50479) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6b09e06f5e3b80bd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50491)

  **Форма вызова [`ma_sound_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50491):**

  ```lm2
  audio\miniaudio\ma_sound_get_time_in_pcm_frames(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79637) · [Адаптер LMX: audio.lm2:50479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50479)

  Источник: [miniaudio.h:11476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11476) · [Адаптер LMX: audio.lm2:50479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50479) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50479)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3eac4258168e7594).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50401)

  **Форма вызова [`ma_sound_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50401):**

  ```lm2
  audio\miniaudio\ma_sound_get_volume(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79115) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  Источник: [miniaudio.h:11425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11425) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d39c728eeb41f885).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49731)

  Устарело. Будет удалено в версии 0.12. Вместо этого используйте ma_sound_config_2().

  **Форма вызова [`ma_sound_group_config_init`](../../docs/core_catalog/bindings/audio.lm2#L49731):**

  ```lm2
  audio\miniaudio\ma_sound_group_config_init()
  ```

  **Реализация в заголовке:** [miniaudio.h:77704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-77704) · [Адаптер LMX: audio.lm2:49725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49725)

  Источник: [miniaudio.h:11292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11292) · [Адаптер LMX: audio.lm2:49725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-49725)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_6ad968473b50712b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51190)

  Будет переименован в ma_sound_config_init() в версии 0.12.

  **Форма вызова [`ma_sound_group_config_init_2`](../../docs/core_catalog/bindings/audio.lm2#L51190):**

  ```lm2
  audio\miniaudio\ma_sound_group_config_init_2(input_pEngine)
  ```

  **Реализация в заголовке:** [miniaudio.h:77709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-77709) · [Адаптер LMX: audio.lm2:51183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51183)

  Источник: [miniaudio.h:11293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11293) · [Адаптер LMX: audio.lm2:51183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51183) · [miniaudio.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-294) · [Адаптер LMX: audio.lm2:51183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51183)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0cfce4c1e172eb5d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L51773)

  **Форма вызова [`ma_sound_group_get_current_fade_volume`](../../docs/core_catalog/bindings/audio.lm2#L51773):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_current_fade_volume(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80133) · [Адаптер LMX: audio.lm2:51767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51767)

  Источник: [miniaudio.h:11538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11538) · [Адаптер LMX: audio.lm2:51767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51767) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51767)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5fd19045e0bab794).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50714)

  **Форма вызова [`ma_sound_group_get_engine`](../../docs/core_catalog/bindings/audio.lm2#L50714):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_engine(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79908) · [Адаптер LMX: audio.lm2:50708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50708)

  Источник: [miniaudio.h:11493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11493) · [Адаптер LMX: audio.lm2:50708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50708) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50708)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f415854e1573d502).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50562)

  **Форма вызова [`ma_sound_group_get_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L50562):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_max_distance(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80088) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11529) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7a6e7bbea421627d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50568)

  **Форма вызова [`ma_sound_group_get_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L50568):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_max_gain(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80068) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11525) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_48e234147e6db4ea).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50574)

  **Форма вызова [`ma_sound_group_get_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L50574):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_min_distance(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80078) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11527) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_8991834af02584d2).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50580)

  **Форма вызова [`ma_sound_group_get_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L50580):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_min_gain(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80058) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11523) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_22efb08efe10d3f9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50592)

  **Форма вызова [`ma_sound_group_get_pitch`](../../docs/core_catalog/bindings/audio.lm2#L50592):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_pitch(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79958) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11503) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_75420a6b7e81de2a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50598)

  **Форма вызова [`ma_sound_group_get_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L50598):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_rolloff(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80048) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11521) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_26923efae70e5a02).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50676)

  **Форма вызова [`ma_sound_group_get_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L50676):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_time_in_pcm_frames(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80163) · [Адаптер LMX: audio.lm2:50670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50670)

  Источник: [miniaudio.h:11544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11544) · [Адаптер LMX: audio.lm2:50670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50670) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50670)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_61b2edb0ba9685a4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50604)

  **Форма вызова [`ma_sound_group_get_volume`](../../docs/core_catalog/bindings/audio.lm2#L50604):**

  ```lm2
  audio\miniaudio\ma_sound_group_get_volume(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79928) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  Источник: [miniaudio.h:11497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11497) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50544)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2eaafffbcd0dc9d7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L45192)

  **Форма вызова [`ma_sound_group_init`](../../docs/core_catalog/bindings/audio.lm2#L45192):**

  ```lm2
  audio\miniaudio\ma_sound_group_init(input_pEngine input_flags input_pParentGroup input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79864) · [Адаптер LMX: audio.lm2:45178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45178)

  Источник: [miniaudio.h:11490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11490) · [Адаптер LMX: audio.lm2:45178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45178) · [miniaudio.h:79864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79864) · [Адаптер LMX: audio.lm2:45178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45178)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_31b83c969e9c468e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45287)

  **Форма вызова [`ma_sound_group_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45287):**

  ```lm2
  audio\miniaudio\ma_sound_group_init_ex(input_pEngine input_pConfig input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79872) · [Адаптер LMX: audio.lm2:45275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45275)

  Источник: [miniaudio.h:11491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11491) · [Адаптер LMX: audio.lm2:45275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45275) · [miniaudio.h:79872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79872) · [Адаптер LMX: audio.lm2:45275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45275)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_acbaa9fd3cdfd7ab).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50624)

  **Форма вызова [`ma_sound_group_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50624):**

  ```lm2
  audio\miniaudio\ma_sound_group_is_playing(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:80158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80158) · [Адаптер LMX: audio.lm2:50618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50618)

  Источник: [miniaudio.h:11543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11543) · [Адаптер LMX: audio.lm2:50618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50618) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:50618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50618)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c2c17f5fe84245a6).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48475)

  **Форма вызова [`ma_sound_group_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48475):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_fade_in_milliseconds(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:80128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80128) · [Адаптер LMX: audio.lm2:48464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48464)

  Источник: [miniaudio.h:11537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11537) · [Адаптер LMX: audio.lm2:48464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48464) · [miniaudio.h:80128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80128) · [Адаптер LMX: audio.lm2:48464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48464)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_467cd7212e5f2640).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48460)

  **Форма вызова [`ma_sound_group_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48460):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_fade_in_pcm_frames(input_pGroup input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:80123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80123) · [Адаптер LMX: audio.lm2:48449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48449)

  Источник: [miniaudio.h:11536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11536) · [Адаптер LMX: audio.lm2:48449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48449) · [miniaudio.h:80123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80123) · [Адаптер LMX: audio.lm2:48449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48449)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e529268f00a172dc).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48321)

  **Форма вызова [`ma_sound_group_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48321):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_max_distance(input_pGroup input_maxDistance)
  ```

  **Реализация в заголовке:** [miniaudio.h:80083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80083) · [Адаптер LMX: audio.lm2:48314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48314)

  Источник: [miniaudio.h:11528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11528) · [Адаптер LMX: audio.lm2:48314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48314) · [miniaudio.h:80083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80083) · [Адаптер LMX: audio.lm2:48314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48314)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a7d6558954b12616).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48332)

  **Форма вызова [`ma_sound_group_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48332):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_max_gain(input_pGroup input_maxGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:80063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80063) · [Адаптер LMX: audio.lm2:48325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48325)

  Источник: [miniaudio.h:11524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11524) · [Адаптер LMX: audio.lm2:48325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48325) · [miniaudio.h:80063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80063) · [Адаптер LMX: audio.lm2:48325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48325)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5333d5ce962acfe).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48343)

  **Форма вызова [`ma_sound_group_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48343):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_min_distance(input_pGroup input_minDistance)
  ```

  **Реализация в заголовке:** [miniaudio.h:80073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80073) · [Адаптер LMX: audio.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48336)

  Источник: [miniaudio.h:11526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11526) · [Адаптер LMX: audio.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48336) · [miniaudio.h:80073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80073) · [Адаптер LMX: audio.lm2:48336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48336)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d424b97ca721bebb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48354)

  **Форма вызова [`ma_sound_group_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48354):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_min_gain(input_pGroup input_minGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:80053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80053) · [Адаптер LMX: audio.lm2:48347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48347)

  Источник: [miniaudio.h:11522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11522) · [Адаптер LMX: audio.lm2:48347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48347) · [miniaudio.h:80053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80053) · [Адаптер LMX: audio.lm2:48347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48347)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2467fef6928b680d).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48376)

  **Форма вызова [`ma_sound_group_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48376):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_pitch(input_pGroup input_pitch)
  ```

  **Реализация в заголовке:** [miniaudio.h:79953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79953) · [Адаптер LMX: audio.lm2:48369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48369)

  Источник: [miniaudio.h:11502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11502) · [Адаптер LMX: audio.lm2:48369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48369) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:48369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48369)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_57b79e06fdabc2b7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48387)

  **Форма вызова [`ma_sound_group_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48387):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_rolloff(input_pGroup input_rolloff)
  ```

  **Реализация в заголовке:** [miniaudio.h:80043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80043) · [Адаптер LMX: audio.lm2:48380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48380)

  Источник: [miniaudio.h:11520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11520) · [Адаптер LMX: audio.lm2:48380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48380) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:48380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48380)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_2b4c80dad36d9b2e).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48569)

  **Форма вызова [`ma_sound_group_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48569):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_start_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:80143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80143) · [Адаптер LMX: audio.lm2:48561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48561)

  Источник: [miniaudio.h:11540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11540) · [Адаптер LMX: audio.lm2:48561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48561) · [miniaudio.h:80143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80143) · [Адаптер LMX: audio.lm2:48561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48561)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4f54e1287e1bbcee).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48549)

  **Форма вызова [`ma_sound_group_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48549):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_start_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:80138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80138) · [Адаптер LMX: audio.lm2:48541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48541)

  Источник: [miniaudio.h:11539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11539) · [Адаптер LMX: audio.lm2:48541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48541) · [miniaudio.h:80138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80138) · [Адаптер LMX: audio.lm2:48541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_13bb3a4ff81c16e9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48577)

  **Форма вызова [`ma_sound_group_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48577):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_stop_time_in_milliseconds(input_pGroup input_absoluteGlobalTimeInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:80153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80153) · [Адаптер LMX: audio.lm2:48561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48561)

  Источник: [miniaudio.h:11542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11542) · [Адаптер LMX: audio.lm2:48561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48561) · [miniaudio.h:80153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80153) · [Адаптер LMX: audio.lm2:48561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48561)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3577a9e659da4cd9).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48557)

  **Форма вызова [`ma_sound_group_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48557):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_stop_time_in_pcm_frames(input_pGroup input_absoluteGlobalTimeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:80148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80148) · [Адаптер LMX: audio.lm2:48541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48541)

  Источник: [miniaudio.h:11541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11541) · [Адаптер LMX: audio.lm2:48541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48541) · [miniaudio.h:80148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-80148) · [Адаптер LMX: audio.lm2:48541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48541)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4d2528ee5beacae8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48399)

  **Форма вызова [`ma_sound_group_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48399):**

  ```lm2
  audio\miniaudio\ma_sound_group_set_volume(input_pGroup input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:79923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79923) · [Адаптер LMX: audio.lm2:48391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48391)

  Источник: [miniaudio.h:11496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11496) · [Адаптер LMX: audio.lm2:48391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48391) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:48391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48391)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1e8fb5b7ec9730ca).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L51783)

  **Форма вызова [`ma_sound_group_start`](../../docs/core_catalog/bindings/audio.lm2#L51783):**

  ```lm2
  audio\miniaudio\ma_sound_group_start(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79913) · [Адаптер LMX: audio.lm2:51777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51777)

  Источник: [miniaudio.h:11494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11494) · [Адаптер LMX: audio.lm2:51777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51777) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51777)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_00730a1e4e9b3c35).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L51789)

  **Форма вызова [`ma_sound_group_stop`](../../docs/core_catalog/bindings/audio.lm2#L51789):**

  ```lm2
  audio\miniaudio\ma_sound_group_stop(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79918) · [Адаптер LMX: audio.lm2:51777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51777)

  Источник: [miniaudio.h:11495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11495) · [Адаптер LMX: audio.lm2:51777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51777) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51777)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_235e13a2ef6f3645).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51798)

  **Форма вызова [`ma_sound_group_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51798):**

  ```lm2
  audio\miniaudio\ma_sound_group_uninit(input_pGroup)
  ```

  **Реализация в заголовке:** [miniaudio.h:79903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79903) · [Адаптер LMX: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51793)

  Источник: [miniaudio.h:11492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11492) · [Адаптер LMX: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51793) · [miniaudio.h:11290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11290) · [Адаптер LMX: audio.lm2:51793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51793)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0c98b2e8aaf1cbe5).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45311)

  **Форма вызова [`ma_sound_init_copy`](../../docs/core_catalog/bindings/audio.lm2#L45311):**

  ```lm2
  audio\miniaudio\ma_sound_init_copy(input_pEngine input_pExistingSound input_flags input_pGroup input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:78875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78875) · [Адаптер LMX: audio.lm2:45292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45292)

  Источник: [miniaudio.h:11409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11409) · [Адаптер LMX: audio.lm2:45292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45292) · [miniaudio.h:78875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78875) · [Адаптер LMX: audio.lm2:45292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45292)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_17a1a7fd6a23dd4a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45270)

  **Форма вызова [`ma_sound_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L45270):**

  ```lm2
  audio\miniaudio\ma_sound_init_ex(input_pEngine input_pConfig input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:78940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78940) · [Адаптер LMX: audio.lm2:45257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45257)

  Источник: [miniaudio.h:11412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11412) · [Адаптер LMX: audio.lm2:45257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45257) · [miniaudio.h:11252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11252) · [Адаптер LMX: audio.lm2:45257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45257)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_340f7a27a97bef21).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L45334)

  **Форма вызова [`ma_sound_init_from_data_source`](../../docs/core_catalog/bindings/audio.lm2#L45334):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_data_source(input_pEngine input_pDataSource input_flags input_pGroup input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:78931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78931) · [Адаптер LMX: audio.lm2:45316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45316)

  Источник: [miniaudio.h:11411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11411) · [Адаптер LMX: audio.lm2:45316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45316) · [miniaudio.h:78931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78931) · [Адаптер LMX: audio.lm2:45316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45316)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7d2383271bdc8ed7).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L44997)

  **Форма вызова [`ma_sound_init_from_file`](../../docs/core_catalog/bindings/audio.lm2#L44997):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_file(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:78841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78841) · [Адаптер LMX: audio.lm2:44978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44978)

  Источник: [miniaudio.h:11407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11407) · [Адаптер LMX: audio.lm2:44978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44978) · [miniaudio.h:78841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78841) · [Адаптер LMX: audio.lm2:44978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-44978)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_785d81b08ec3d4c5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45056)

  **Форма вызова [`ma_sound_init_from_file_w`](../../docs/core_catalog/bindings/audio.lm2#L45056):**

  ```lm2
  audio\miniaudio\ma_sound_init_from_file_w(input_pEngine input_pFilePath input_flags input_pGroup input_pDoneFence input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:78858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78858) · [Адаптер LMX: audio.lm2:45037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45037)

  Источник: [miniaudio.h:11408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11408) · [Адаптер LMX: audio.lm2:45037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45037) · [miniaudio.h:78858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78858) · [Адаптер LMX: audio.lm2:45037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-45037)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0b344a99e0437abd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50427)

  **Форма вызова [`ma_sound_is_looping`](../../docs/core_catalog/bindings/audio.lm2#L50427):**

  ```lm2
  audio\miniaudio\ma_sound_is_looping(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79671) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415)

  Источник: [miniaudio.h:11479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11479) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_857aaee5766ba158).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50433)

  **Форма вызова [`ma_sound_is_playing`](../../docs/core_catalog/bindings/audio.lm2#L50433):**

  ```lm2
  audio\miniaudio\ma_sound_is_playing(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79628) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415)

  Источник: [miniaudio.h:11475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11475) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:50415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-50415)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_5c9347aadb5e9552).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L51737)

  **Форма вызова [`ma_sound_reset_fade`](../../docs/core_catalog/bindings/audio.lm2#L51737):**

  ```lm2
  audio\miniaudio\ma_sound_reset_fade(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79095) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  Источник: [miniaudio.h:11422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11422) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e111abe8111bd111).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L51743)

  **Форма вызова [`ma_sound_reset_start_time`](../../docs/core_catalog/bindings/audio.lm2#L51743):**

  ```lm2
  audio\miniaudio\ma_sound_reset_start_time(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79085) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  Источник: [miniaudio.h:11420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11420) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_60a34d31841f2100).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L51749)

  **Форма вызова [`ma_sound_reset_stop_time`](../../docs/core_catalog/bindings/audio.lm2#L51749):**

  ```lm2
  audio\miniaudio\ma_sound_reset_stop_time(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79090) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  Источник: [miniaudio.h:11421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11421) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a977a74d05601254).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L51756)

  Сбрасывает затухания и запланированное время остановки. Не стремится вернуться к началу.

  **Форма вызова [`ma_sound_reset_stop_time_and_fade`](../../docs/core_catalog/bindings/audio.lm2#L51756):**

  ```lm2
  audio\miniaudio\ma_sound_reset_stop_time_and_fade(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79100) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  Источник: [miniaudio.h:11423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11423) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b302df93784bc851).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L48741)

  Просто оболочка ma_data_source_seek_to_pcm_frame().

  **Форма вызова [`ma_sound_seek_to_pcm_frame`](../../docs/core_catalog/bindings/audio.lm2#L48741):**

  ```lm2
  audio\miniaudio\ma_sound_seek_to_pcm_frame(input_pSound input_frameIndex)
  ```

  **Реализация в заголовке:** [miniaudio.h:79699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79699) · [Адаптер LMX: audio.lm2:48732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48732)

  Источник: [miniaudio.h:11481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11481) · [Адаптер LMX: audio.lm2:48732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48732) · [miniaudio.h:79699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79699) · [Адаптер LMX: audio.lm2:48732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9e2a890a97553c29).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L48164)

  Абстракция к ma_sound_seek_to_pcm_frame()

  **Форма вызова [`ma_sound_seek_to_second`](../../docs/core_catalog/bindings/audio.lm2#L48164):**

  ```lm2
  audio\miniaudio\ma_sound_seek_to_second(input_pSound input_seekPointInSeconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:79716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79716) · [Адаптер LMX: audio.lm2:48155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48155)

  Источник: [miniaudio.h:11482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11482) · [Адаптер LMX: audio.lm2:48155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48155) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:48155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48155)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_9a719eec9b433701).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L48652)

  **Форма вызова [`ma_sound_set_end_callback`](../../docs/core_catalog/bindings/audio.lm2#L48652):**

  ```lm2
  audio\miniaudio\ma_sound_set_end_callback(input_pSound input_callback input_pUserData)
  ```

  **Реализация в заголовке:** [miniaudio.h:79846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79846) · [Адаптер LMX: audio.lm2:48642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48642)

  Источник: [miniaudio.h:11488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11488) · [Адаптер LMX: audio.lm2:48642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48642) · [miniaudio.h:79846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79846) · [Адаптер LMX: audio.lm2:48642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48642)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c92edd50a9f6b98c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48252)

  **Форма вызова [`ma_sound_set_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48252):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:79514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79514) · [Адаптер LMX: audio.lm2:48241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48241)

  Источник: [miniaudio.h:11465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11465) · [Адаптер LMX: audio.lm2:48241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48241) · [miniaudio.h:79514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79514) · [Адаптер LMX: audio.lm2:48241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48241)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_d5e427b21b354ff8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48237)

  **Форма вызова [`ma_sound_set_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48237):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79505) · [Адаптер LMX: audio.lm2:48226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48226)

  Источник: [miniaudio.h:11464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11464) · [Адаптер LMX: audio.lm2:48226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48226) · [miniaudio.h:79505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79505) · [Адаптер LMX: audio.lm2:48226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48226)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b2c8fd1d3c466c69).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48287)

  **Форма вызова [`ma_sound_set_fade_start_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48287):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_start_in_milliseconds(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInMilliseconds input_absoluteGlobalTimeInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:79540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79540) · [Адаптер LMX: audio.lm2:48274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48274)

  Источник: [miniaudio.h:11467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11467) · [Адаптер LMX: audio.lm2:48274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48274) · [miniaudio.h:79540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79540) · [Адаптер LMX: audio.lm2:48274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48274)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_b1f5cd3c0da002b0).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48270)

  **Форма вызова [`ma_sound_set_fade_start_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48270):**

  ```lm2
  audio\miniaudio\ma_sound_set_fade_start_in_pcm_frames(input_pSound input_volumeBeg input_volumeEnd input_fadeLengthInFrames input_absoluteGlobalTimeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79523) · [Адаптер LMX: audio.lm2:48257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48257)

  Источник: [miniaudio.h:11466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11466) · [Адаптер LMX: audio.lm2:48257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48257) · [miniaudio.h:79523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79523) · [Адаптер LMX: audio.lm2:48257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48257)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_e143d072d8cef7d4).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L48612)

  **Форма вызова [`ma_sound_set_looping`](../../docs/core_catalog/bindings/audio.lm2#L48612):**

  ```lm2
  audio\miniaudio\ma_sound_set_looping(input_pSound input_isLooping)
  ```

  **Реализация в заголовке:** [miniaudio.h:79656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79656) · [Адаптер LMX: audio.lm2:48605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48605)

  Источник: [miniaudio.h:11478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11478) · [Адаптер LMX: audio.lm2:48605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48605) · [miniaudio.h:79656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79656) · [Адаптер LMX: audio.lm2:48605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48605)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_3db215562ed33b30).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48085)

  **Форма вызова [`ma_sound_set_max_distance`](../../docs/core_catalog/bindings/audio.lm2#L48085):**

  ```lm2
  audio\miniaudio\ma_sound_set_max_distance(input_pSound input_maxDistance)
  ```

  **Реализация в заголовке:** [miniaudio.h:79420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79420) · [Адаптер LMX: audio.lm2:48078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48078)

  Источник: [miniaudio.h:11456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11456) · [Адаптер LMX: audio.lm2:48078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48078) · [miniaudio.h:79420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79420) · [Адаптер LMX: audio.lm2:48078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48078)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_eb24583df8506cdd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48096)

  **Форма вызова [`ma_sound_set_max_gain`](../../docs/core_catalog/bindings/audio.lm2#L48096):**

  ```lm2
  audio\miniaudio\ma_sound_set_max_gain(input_pSound input_maxGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:79384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79384) · [Адаптер LMX: audio.lm2:48089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48089)

  Источник: [miniaudio.h:11452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11452) · [Адаптер LMX: audio.lm2:48089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48089) · [miniaudio.h:79384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79384) · [Адаптер LMX: audio.lm2:48089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48089)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_4d3e8ec4762a0968).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48107)

  **Форма вызова [`ma_sound_set_min_distance`](../../docs/core_catalog/bindings/audio.lm2#L48107):**

  ```lm2
  audio\miniaudio\ma_sound_set_min_distance(input_pSound input_minDistance)
  ```

  **Реализация в заголовке:** [miniaudio.h:79402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79402) · [Адаптер LMX: audio.lm2:48100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48100)

  Источник: [miniaudio.h:11454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11454) · [Адаптер LMX: audio.lm2:48100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48100) · [miniaudio.h:79402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79402) · [Адаптер LMX: audio.lm2:48100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48100)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_7ef6d6020cdf2c68).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48118)

  **Форма вызова [`ma_sound_set_min_gain`](../../docs/core_catalog/bindings/audio.lm2#L48118):**

  ```lm2
  audio\miniaudio\ma_sound_set_min_gain(input_pSound input_minGain)
  ```

  **Реализация в заголовке:** [miniaudio.h:79366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79366) · [Адаптер LMX: audio.lm2:48111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48111)

  Источник: [miniaudio.h:11450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11450) · [Адаптер LMX: audio.lm2:48111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48111) · [miniaudio.h:79366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79366) · [Адаптер LMX: audio.lm2:48111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48111)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_a99e860ff2cec42c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48140)

  **Форма вызова [`ma_sound_set_pitch`](../../docs/core_catalog/bindings/audio.lm2#L48140):**

  ```lm2
  audio\miniaudio\ma_sound_set_pitch(input_pSound input_pitch)
  ```

  **Реализация в заголовке:** [miniaudio.h:79164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79164) · [Адаптер LMX: audio.lm2:48133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48133)

  Источник: [miniaudio.h:11430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11430) · [Адаптер LMX: audio.lm2:48133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48133) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:48133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48133)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_643f3520eb4d397b).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48151)

  **Форма вызова [`ma_sound_set_rolloff`](../../docs/core_catalog/bindings/audio.lm2#L48151):**

  ```lm2
  audio\miniaudio\ma_sound_set_rolloff(input_pSound input_rolloff)
  ```

  **Реализация в заголовке:** [miniaudio.h:79348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79348) · [Адаптер LMX: audio.lm2:48144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48144)

  Источник: [miniaudio.h:11448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11448) · [Адаптер LMX: audio.lm2:48144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48144) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:48144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48144)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_0a2754d3601a1a6c).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48697)

  **Форма вызова [`ma_sound_set_start_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48697):**

  ```lm2
  audio\miniaudio\ma_sound_set_start_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:79571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79571) · [Адаптер LMX: audio.lm2:48689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48689)

  Источник: [miniaudio.h:11470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11470) · [Адаптер LMX: audio.lm2:48689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48689) · [miniaudio.h:79571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79571) · [Адаптер LMX: audio.lm2:48689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_56c67843b41b78e8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48677)

  **Форма вызова [`ma_sound_set_start_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48677):**

  ```lm2
  audio\miniaudio\ma_sound_set_start_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79562) · [Адаптер LMX: audio.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48669)

  Источник: [miniaudio.h:11469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11469) · [Адаптер LMX: audio.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48669) · [miniaudio.h:79562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79562) · [Адаптер LMX: audio.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48669)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_1951485dca614afd).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48705)

  **Форма вызова [`ma_sound_set_stop_time_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48705):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_in_milliseconds(input_pSound input_absoluteGlobalTimeInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:79589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79589) · [Адаптер LMX: audio.lm2:48689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48689)

  Источник: [miniaudio.h:11472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11472) · [Адаптер LMX: audio.lm2:48689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48689) · [miniaudio.h:79589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79589) · [Адаптер LMX: audio.lm2:48689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48689)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_f22318cf42184032).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48685)

  **Форма вызова [`ma_sound_set_stop_time_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48685):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_in_pcm_frames(input_pSound input_absoluteGlobalTimeInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79580) · [Адаптер LMX: audio.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48669)

  Источник: [miniaudio.h:11471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11471) · [Адаптер LMX: audio.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48669) · [miniaudio.h:79580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79580) · [Адаптер LMX: audio.lm2:48669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48669)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_de63e0e4c01caa91).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48768)

  **Форма вызова [`ma_sound_set_stop_time_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48768):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_with_fade_in_milliseconds(input_pSound input_stopAbsoluteGlobalTimeInMilliseconds input_fadeLengthInMilliseconds)
  ```

  **Реализация в заголовке:** [miniaudio.h:79615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79615) · [Адаптер LMX: audio.lm2:48759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48759)

  Источник: [miniaudio.h:11474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11474) · [Адаптер LMX: audio.lm2:48759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48759) · [miniaudio.h:79615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79615) · [Адаптер LMX: audio.lm2:48759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48759)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_ef54d6e36c41c5bb).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48755)

  **Форма вызова [`ma_sound_set_stop_time_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48755):**

  ```lm2
  audio\miniaudio\ma_sound_set_stop_time_with_fade_in_pcm_frames(input_pSound input_stopAbsoluteGlobalTimeInFrames input_fadeLengthInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79598) · [Адаптер LMX: audio.lm2:48746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48746)

  Источник: [miniaudio.h:11473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11473) · [Адаптер LMX: audio.lm2:48746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48746) · [miniaudio.h:79598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79598) · [Адаптер LMX: audio.lm2:48746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48746)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_cc57a9d281f978d8).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48176)

  **Форма вызова [`ma_sound_set_volume`](../../docs/core_catalog/bindings/audio.lm2#L48176):**

  ```lm2
  audio\miniaudio\ma_sound_set_volume(input_pSound input_volume)
  ```

  **Реализация в заголовке:** [miniaudio.h:79106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79106) · [Адаптер LMX: audio.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48168)

  Источник: [miniaudio.h:11424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11424) · [Адаптер LMX: audio.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48168) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:48168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48168)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_773fad982a54748a).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L51722)

  **Форма вызова [`ma_sound_start`](../../docs/core_catalog/bindings/audio.lm2#L51722):**

  ```lm2
  audio\miniaudio\ma_sound_start(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79020) · [Адаптер LMX: audio.lm2:51716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51716)

  Источник: [miniaudio.h:11416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11416) · [Адаптер LMX: audio.lm2:51716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51716) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51716)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_597e0e7cb7da1597).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L51728)

  **Форма вызова [`ma_sound_stop`](../../docs/core_catalog/bindings/audio.lm2#L51728):**

  ```lm2
  audio\miniaudio\ma_sound_stop(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:79048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79048) · [Адаптер LMX: audio.lm2:51716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51716)

  Источник: [miniaudio.h:11417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11417) · [Адаптер LMX: audio.lm2:51716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51716) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51716)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_c5759ee2ec2aba64).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48719)

  Перезапишет любую запланированную остановку и исчезновение. Если вы хотите перезапустить звук, сначала сбросьте его с помощью `ma_sound_reset_stop_time_and_fade()`. В будущем планируется сделать это менее неловким.

  **Форма вызова [`ma_sound_stop_with_fade_in_milliseconds`](../../docs/core_catalog/bindings/audio.lm2#L48719):**

  ```lm2
  audio\miniaudio\ma_sound_stop_with_fade_in_milliseconds(input_pSound input_fadeLengthInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79072) · [Адаптер LMX: audio.lm2:48709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48709)

  Источник: [miniaudio.h:11419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11419) · [Адаптер LMX: audio.lm2:48709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48709) · [miniaudio.h:79072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79072) · [Адаптер LMX: audio.lm2:48709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48709)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_937c0d6f4d967263).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48728)

  Перезапишет любую запланированную остановку и исчезновение. Если вы хотите перезапустить звук, сначала сбросьте его с помощью `ma_sound_reset_stop_time_and_fade()`. В будущем планируется сделать это менее неловким.

  **Форма вызова [`ma_sound_stop_with_fade_in_pcm_frames`](../../docs/core_catalog/bindings/audio.lm2#L48728):**

  ```lm2
  audio\miniaudio\ma_sound_stop_with_fade_in_pcm_frames(input_pSound input_fadeLengthInFrames)
  ```

  **Реализация в заголовке:** [miniaudio.h:79060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79060) · [Адаптер LMX: audio.lm2:48709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48709)

  Источник: [miniaudio.h:11418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11418) · [Адаптер LMX: audio.lm2:48709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48709) · [miniaudio.h:79060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-79060) · [Адаптер LMX: audio.lm2:48709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-48709)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dcf49de8ace13dd3).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Импульсно-кодовая модуляция](https://ru.wikipedia.org/wiki/%D0%98%D0%BC%D0%BF%D1%83%D0%BB%D1%8C%D1%81%D0%BD%D0%BE-%D0%BA%D0%BE%D0%B4%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51762)

  **Форма вызова [`ma_sound_uninit`](../../docs/core_catalog/bindings/audio.lm2#L51762):**

  ```lm2
  audio\miniaudio\ma_sound_uninit(input_pSound)
  ```

  **Реализация в заголовке:** [miniaudio.h:78973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-78973) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  Источник: [miniaudio.h:11413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11413) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732) · [miniaudio.h:11257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=ru#line-11257) · [Адаптер LMX: audio.lm2:51732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-51732)

  [Полная справка](../../docs/core_catalog/bindings/help/media_miniaudio.ru.md#method-capi_dffa10a37ea003ce).

  **По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Digital audio (англ.)](https://en.wikipedia.org/wiki/Digital_audio) · [Википедия: Цифровая звукозапись](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B7%D0%B2%D1%83%D0%BA%D0%BE%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Репозиторий: miniaudio](https://github.com/mackron/miniaudio)

<a id="example-capi_148441c4effa8003"></a>
### Пример на LMX · `cs_get_channel_count`

Перед обработкой записи узнаем число звуковых каналов в загруженном источнике.

```lm2
MonoSource:
    const: recording :@audio\cute_sound\cs_audio_source_t
    return: int
    run:
        channels :int audio\cute_sound\cs_get_channel_count(recording)
        return: channels = 1
```

Монофоническая запись даёт один канал. Метод поможет выбрать обработку для одного канала.

[`cs_get_channel_count`](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#method-capi_148441c4effa8003) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_sound.help.lm2#L60)

**Практические примеры**

- [Загрузить WAV-источник без звукового устройства](../../docs/core_catalog/bindings/help/bundles_extra_cute_sound.ru.md#scenario-more_systems_cute_sound_wav)
