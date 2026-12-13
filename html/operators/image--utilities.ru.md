# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76410) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2282) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67077) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71151) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L72503) | Декодирование baseline JPEG в буферы библиотеки. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L68125) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L66589) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |

<a id="purpose-utilities"></a>
## Контексты, память и диагностика

Контексты хранят параметры и рабочую память декодеров. Здесь также находятся самостоятельные помощники из того же набора исходников: контейнеры, целочисленные вычисления, шум и синтез сигнала. Они разделены по назначению ниже.

<a id="family-utilities-wave"></a>
### Синтез звуковой волны

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `hex` | Состояние генератора волны. |
| `num_samples`, `output`, `freq` | Число выходных отсчётов, массив результата и частота в циклах на один отсчёт. |
| `reflect`, `peak_time`, `half_height`, `zero_wait` | Форма волны: отражение, положение пика, значение в конце полупериода и пауза на нуле. |
| `width`, `oversample`, `user_buffer` | Настройки рабочего фильтра и предоставленная приложением рабочая память. |

- [`image\hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L77246)

  описание см. в документации выше

  **Форма вызова [`hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L77246):**

  ```lm2
  image\stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Reflection тестируется как 0 или ненулевой peak_time привязан к 0..1
  half_height  не закреплен zero_wait зафиксирован к 0..1

  </details>

  **Реализация в заголовке:** [stb_hexwave.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-287) · [Адаптер LMX: image.lm2:77232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77232)

  Источник: [stb_hexwave.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-242) · [Адаптер LMX: image.lm2:77232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77232) · [stb_hexwave.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-249) · [Адаптер LMX: image.lm2:77232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77232)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9ffe55bb7492a493).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L77256)

  user_buffer: передать тот же parameter, что и в hexwave_init.

  **Форма вызова [`hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L77256):**

  ```lm2
  image\stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  **Реализация в заголовке:** [stb_hexwave.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-297) · [Адаптер LMX: image.lm2:77232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77232)

  Источник: [stb_hexwave.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-239) · [Адаптер LMX: image.lm2:77232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77232) · [stb_hexwave.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-241) · [Адаптер LMX: image.lm2:77232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77232)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_612c5e95808b5b36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L77159)

  buffer должен быть NULL или 4*(ширина*(oversample+1)*2 +

  **Форма вызова [`hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L77159):**

  ```lm2
  image\stb\hexwave_init(input_width input_oversample input_user_buffer)
  ```

  **Реализация в заголовке:** [stb_hexwave.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:77149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77149)

  Источник: [stb_hexwave.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-556) · [Адаптер LMX: image.lm2:77149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77149) · [stb_hexwave.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-228) · [Адаптер LMX: image.lm2:77149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_bb1dbabe2b2e2978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L78946)

  ширина: размер BLEP, из 4..64, больше работает медленнее и больше memory, но меньше псевдонимов. Передискретизация: 2+, количество позиций подвыборки, больший размер использует больше memory, но меньше шума 16*width*(oversample+1) byte, должен оставаться выделенным, пока библиотека технически, для этого требуется только: 8*( ширина * (передискретизация + 1)) + 8*((ширина * передискретизация) + 1) byte

  **Форма вызова [`hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L78946):**

  ```lm2
  image\stb\hexwave_shutdown(input_user_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ширина может быть больше, чем 64, если вы зададите для STB_HEXWAVE_MAX_BLEP_LENGTH большее значение.

  </details>

  **Реализация в заголовке:** [stb_hexwave.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-546) · [Адаптер LMX: image.lm2:78937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78937)

  Источник: [stb_hexwave.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:78937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78937) · [stb_hexwave.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-238) · [Адаптер LMX: image.lm2:78937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_91d4e43789850ccd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L77641)

  см. документы

  **Форма вызова [`hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L77641):**

  ```lm2
  image\stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
  ```

  <a id="worked-capi_16f4cf6b52e69e2f"></a>
  **Пример на LMX · `hexwave_generate_samples`**

  Посчитаем вызовы `hexwave_generate_samples` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\stb\hexwave_generate_samples(output num_samples hex freq)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [stb_hexwave.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-418) · [Адаптер LMX: image.lm2:77629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77629)

  Источник: [stb_hexwave.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-250) · [Адаптер LMX: image.lm2:77629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77629) · [stb_hexwave.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:77629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_16f4cf6b52e69e2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-utilities-arithmetic"></a>
### Целочисленные вычисления и шум

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Делимое и делитель. Суффиксы floor/ceil/trunc выбирают направление округления частного и согласованный с ним остаток. |

- [`image\stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L76667)

  **Форма вызова [`stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L76667):**

  ```lm2
  image\stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-115) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  Источник: [stb_divide.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-83) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6da1feb467611d74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L76673)

  **Форма вызова [`stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L76673):**

  ```lm2
  image\stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-106) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  Источник: [stb_divide.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-82) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_39ab95dbb7d5c659).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L76679)

  **Форма вызова [`stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L76679):**

  ```lm2
  image\stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-101) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  Источник: [stb_divide.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_39e65f8f6d8fb969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L76685)

  **Форма вызова [`stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L76685):**

  ```lm2
  image\stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  <a id="worked-capi_fb06337e95c622d7"></a>
  **Пример на LMX · `stb_mod_eucl`**

  Сверим ответ `stb_mod_eucl` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := image\stb\stb_mod_eucl(value_to_be_divided value_to_divide_by)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [stb_divide.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-138) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  Источник: [stb_divide.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-86) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fb06337e95c622d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L76691)

  **Форма вызова [`stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L76691):**

  ```lm2
  image\stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-129) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  Источник: [stb_divide.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-85) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cf6cf2931639ebc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L76697)

  **Форма вызова [`stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L76697):**

  ```lm2
  image\stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  **Реализация в заголовке:** [stb_divide.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-124) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  Источник: [stb_divide.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-84) · [Адаптер LMX: image.lm2:76660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5b1fcd9f44886e77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="example-capi_6da1feb467611d74"></a>
#### Пример на LMX · `stb_div_eucl`

Распределим индекс −7 по трём ячейкам кольцевого буфера. При евклидовом делении остаток лежит между нулём и делителем, не включая делитель.

```lm2
PositiveRemainder:
    return: int
    run:
        int: dividend := -7
        int: divisor := 3
        int: quotient := image\stb\stb_div_eucl(dividend divisor)
        return: dividend - quotient * divisor
```

Частное равно −3. Вычитая произведение −3 × 3 из −7, получаем индекс 2.

[`stb_div_eucl`](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6da1feb467611d74) · [Исходные данные](../../docs/core_catalog/bindings/base_stb.help.lm2#L56) · [Проверка вызова](../../docs/core_catalog/bindings/base_stb.help.lm2#L70)

**Практические примеры**

- [Уложить прямоугольники в атлас текстур](../../docs/core_catalog/bindings/help/base_stb.ru.md#scenario-stb-pack-atlas)

<a id="family-utilities-errors"></a>
### Сообщения об ошибках

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `err` | Код ошибки для spng_strerror. stbi_failure_reason не принимает аргументов и возвращает описание последнего отказа декодера. |

- [`image\spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L67095)

  **Фрагмент исходного примера:**

  ```c
  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

  if(ret)
  {
      printf("spng_encode_image() error: %s\n", spng_strerror(ret));
      goto encode_error;
  }

  size_t png_size;
  void *png_buf = NULL;

  /* Get the internal buffer of the finished PNG */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L67095):**

  ```lm2
  image\libspng\spng_strerror(input_err)
  ```

  <a id="worked-capi_62a2bb3ea6e3219e"></a>
  **Пример на LMX · `spng_strerror`**

  Сохраним адрес, возвращённый `spng_strerror`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := image\libspng\spng_strerror(err)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [spng.c:6041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6041)

  Источник: [spng.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:67090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67090) · [example.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-39)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_62a2bb3ea6e3219e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:530 (libspng: spng_strerror)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:67090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67090)

- [`image\stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L78816)

  **Форма вызова [`stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L78816):**

  ```lm2
  image\stb\stbi_failure_reason()
  ```

  **Реализация в заголовке:** [stb_image.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1033) · [Адаптер LMX: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78805)

  Источник: [stb_image.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9faf0fed717456d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:530 (stb: stbi_failure_reason)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-530) · [Адаптер LMX: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78805)

<a id="family-utilities-memory"></a>
### Память и завершение работы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Завершаемый контекст или описание изображения. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Выделенная память для освобождения соответствующей библиотекой. |
| `size`, `sz`, `nelem` | Размер выделяемого блока или число элементов. |
| `file`, `line` | Место вызова для учёта выделений памяти. |

- [`image\WebPFree`](../../docs/core_catalog/bindings/image.lm2#L70456)

  Освобождает memory, возвращаемую function WebPDecode*() (из decode.h).

  **Фрагмент исходного примера:**

  ```c
  }

  void ExUtilDeleteCommandLineArguments(CommandLineArguments* const args) {
    if (args != NULL) {
      if (args->own_argv) {
        WebPFree((void*)args->argv);
        WebPDataClear(&args->argv_data);
      }
      ResetCommandLineArguments(0, NULL, args);
    }
  }

  #define MAX_ARGC 16384
  ```

  Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPFree`](../../docs/core_catalog/bindings/image.lm2#L70456):**

  ```lm2
  image\libwebp\WebPFree(input_ptr)
  ```

  <a id="worked-capi_3cb9e938104f69fa"></a>
  **Пример на LMX · `WebPFree`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      image\libwebp\WebPFree(ptr)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `WebPFree`.

  **Реализация C:** [utils.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-230)

  Источник: [types.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-86) · [Адаптер LMX: image.lm2:70451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70451) · [types.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-87) · [Адаптер LMX: image.lm2:70451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70451)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3cb9e938104f69fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L70857)

  Выделяет 'size' byte memory. Возвращает NULL в случае ошибки. memory необходимо освободить, вызвав WebPFree(). Эта function доступна в базовой библиотеке 'libwebp'.

  **Фрагмент исходного примера:**

  ```c

  if (!ExUtilReadFileToWebPData(argv[0], &args->argv_data)) {
    return 0;
  }
  args->own_argv = 1;
  args->argv = (const char**)WebPMalloc(MAX_ARGC * sizeof(*args->argv));
  if (args->argv == NULL) {
    ExUtilDeleteCommandLineArguments(args);
    return 0;
  }

  argc = 0;
  for (cur = strtok((char*)args->argv_data.bytes, sep);
  ```

  Лицензия примера — BSD-3-Clause AND LicenseRef-WebM-Patent-Grant.

  **Форма вызова [`WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L70857):**

  ```lm2
  image\libwebp\WebPMalloc(input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Публичные function API.

  </details>

  **Реализация C:** [utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-226)

  Источник: [utils.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-224) · [types.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Ftypes.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:70850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70850)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_07bd0548b060a900).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L66738)

  Завершите BMP перед уничтожением.

  **Форма вызова [`bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L66738):**

  ```lm2
  image\libnsbmp\bmp_finalise(input_bmp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1378)

  Источник: [libnsbmp.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1377) · [libnsbmp.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-234) · [Адаптер LMX: image.lm2:66733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66733)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_ddb85dd0680666f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:239 (libnsbmp: bmp_finalise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-239) · [Адаптер LMX: image.lm2:66733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66733)

- [`image\cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2520)

  **Форма вызова [`cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2520):**

  ```lm2
  image\cute_png\cp_free_indexed_png(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1544) · [Адаптер LMX: image.lm2:2516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2516)

  Источник: [cute_png.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:2516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2516)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_abf6533300e25000).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2494)

  **Форма вызова [`cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2494):**

  ```lm2
  image\cute_png\cp_free_png(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1352) · [Адаптер LMX: image.lm2:2485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

  Источник: [cute_png.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:2485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2485)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_4f6ded70ef9f9e9e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L66748)

  Завершите ICO перед уничтожением.

  **Форма вызова [`ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L66748):**

  ```lm2
  image\libnsbmp\ico_finalise(input_ico)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1390)

  Источник: [libnsbmp.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1389) · [libnsbmp.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-241) · [Адаптер LMX: image.lm2:66743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66743)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_84657458d9a27d69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:246 (libnsbmp: ico_finalise)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-246) · [Адаптер LMX: image.lm2:66743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66743)

- [`image\lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72103)

  разрушает LodePNGInfo и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

  **Форма вызова [`lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72103):**

  ```lm2
  image\lodepng\lodepng_info_cleanup(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3404)

  Источник: [lodepng.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-774) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074) · [lodepng.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-775) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ca76d96009c1d12e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:775 (lodepng: lodepng_info_cleanup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-775) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

- [`image\lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72119)

  разрушает LodePNGState и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

  **Фрагмент исходного примера:**

  ```c
    free(png);

    /*use image here*/
    /*state contains extra information about the PNG such as text chunks, ...*/

    lodepng_state_cleanup(&state);
    free(image);
  }

  int main(int argc, char *argv[]) {
    const char* filename = argc > 1 ? argv[1] : "test.png";

    decodeOneStep(filename);
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72119):**

  ```lm2
  image\lodepng\lodepng_state_cleanup(input_state)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5656)

  Источник: [lodepng.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-973) · [Адаптер LMX: image.lm2:72114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72114) · [lodepng.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-974) · [Адаптер LMX: image.lm2:72114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72114)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_6d79e94d0697cc07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:974 (lodepng: lodepng_state_cleanup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-974) · [Адаптер LMX: image.lm2:72114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72114)

- [`image\njDone`](../../docs/core_catalog/bindings/image.lm2#L72579)

  njDone: Деинициализировать NanoJPEG. Сбрасывает внутреннее состояние NanoJPEG и освобождает всю memory, выделенную NanoJPEG во время выполнения. После вызова njDone() все еще возможно декодировать другое изображение.

  **Форма вызова [`njDone`](../../docs/core_catalog/bindings/image.lm2#L72579):**

  ```lm2
  image\nanojpeg\njDone()
  ```

  **Реализация C:** [nanojpeg.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-873)

  Источник: [nanojpeg.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-167) · [nanojpeg.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-171)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_7ebc52cc054eafed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L67809)

  **Фрагмент исходного примера:**

  ```c
      /* User owns the buffer after a successful call */
      free(png_buf);

  encode_error:

      spng_ctx_free(ctx);

      return ret;
  }

  const char *color_type_str(enum spng_color_type color_type)
  {
      switch(color_type)
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L67809):**

  ```lm2
  image\libspng\spng_ctx_free(input_ctx)
  ```

  **Реализация C:** [spng.c:4949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4949)

  Источник: [spng.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:67805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67805) · [example.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c6d7dccb26ef706d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:444 (libspng: spng_ctx_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-444) · [Адаптер LMX: image.lm2:67805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67805)

- [`image\stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L78932)

  Бесплатные возвратные значения stb_include_xxx

  **Форма вызова [`stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L78932):**

  ```lm2
  image\stb\stb_include_free(input_p)
  ```

  **Реализация в заголовке:** [stb_include.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-108) · [Адаптер LMX: image.lm2:78927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78927)

  Источник: [stb_include.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:78927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78927) · [stb_include.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-81) · [Адаптер LMX: image.lm2:78927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2fc037672ca2e91b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L78801)

  **Форма вызова [`stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L78801):**

  ```lm2
  image\stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53) · [Адаптер LMX: image.lm2:78790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78790)

  Источник: [stb_leakcheck.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:78790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78790) · [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53) · [Адаптер LMX: image.lm2:78790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78790)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a84a54298b712ddd).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L78855)

  **Форма вызова [`stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L78855):**

  ```lm2
  image\stb\stb_leakcheck_dumpmem()
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:78851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78851)

  Источник: [stb_leakcheck.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:78851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78851)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3cbc31fd45903c4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L78864)

  **Форма вызова [`stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L78864):**

  ```lm2
  image\stb\stb_leakcheck_free(input_ptr)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62) · [Адаптер LMX: image.lm2:78860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78860)

  Источник: [stb_leakcheck.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-160) · [Адаптер LMX: image.lm2:78860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78860) · [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62) · [Адаптер LMX: image.lm2:78860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78860)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c2ebc08b984b8042).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L78785)

  **Форма вызова [`stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L78785):**

  ```lm2
  image\stb\stb_leakcheck_malloc(input_sz input_file input_line)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:78776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78776)

  Источник: [stb_leakcheck.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:78776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78776) · [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:78776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_07a8956af23d230e).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L77562)

  **Форма вызова [`stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L77562):**

  ```lm2
  image\stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
  ```

  **Реализация в заголовке:** [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:77551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77551)

  Источник: [stb_leakcheck.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-159) · [Адаптер LMX: image.lm2:77551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77551) · [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:77551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe7effb7d0d8e951).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L78873)

  освободите загруженное изображение -- это всего лишь free()

  **Форма вызова [`stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L78873):**

  ```lm2
  image\stb\stbi_image_free(input_retval_from_stbi_load)
  ```

  **Реализация в заголовке:** [stb_image.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1164) · [Адаптер LMX: image.lm2:78868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78868)

  Источник: [stb_image.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:78868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78868) · [stb_image.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:78868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9f0f827715e7044d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:533 (stb: stbi_image_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:78868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78868)

<a id="family-utilities-contexts"></a>
### Контексты и параметры

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `lexer` | Действующий контекст PNG, изображения или сканирования текста. |
| `alloc`, `callbacks`, `rw_func`, `user` | Аллокатор, обработчики работы с изображением/потоком и пользовательские данные. |
| `in`, `insize`, `buf`, `len`, `file`, `input_stream`, `input_stream_end`, `store_length`, `string_store` | Входная память/поток и рабочее хранилище сканера. Передаваемые границы определяют доступный диапазон. |
| `option`, `flags`, `value`, `ancillary`, `critical`, `error` | Выбранная настройка, её значение и политика обработки ошибок частей PNG. |
| `w`, `h`, `width`, `height`, `ihdr`, `plte`, `profile`, `profile_size`, `row_info`, `info` | Размеры и описания изображения, палитры, профиля и текущей строки. |
| `name`, `loc`, `offs`, `size`, `where` | Имя, позиция и границы запрашиваемого или устанавливаемого элемента. |

- [`image\bmp_create`](../../docs/core_catalog/bindings/image.lm2#L66641)

  Инициализирует растровое изображение, готовое к его анализу.

  **Результат:** BMP_OK в случае успеха или соответствующий error code.

  **Форма вызова [`bmp_create`](../../docs/core_catalog/bindings/image.lm2#L66641):**

  ```lm2
  image\libnsbmp\bmp_create(input_bmp input_callbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1215)

  Источник: [libnsbmp.c:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1213) · [libnsbmp.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-142) · [Адаптер LMX: image.lm2:66632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66632)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_34ba4595c35d5d30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:149 (libnsbmp: bmp_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-149) · [Адаптер LMX: image.lm2:66632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66632)

- [`image\ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L66686)

  Инициализирует значок, готовый к анализу значка

  **Результат:** BMP_OK в случае успеха или соответствующий error code.

  **Форма вызова [`ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L66686):**

  ```lm2
  image\libnsbmp\ico_collection_create(input_ico input_callbacks)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1227)

  Источник: [libnsbmp.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1225) · [libnsbmp.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:66677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66677)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f46fc262fa2a4665).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:158 (libnsbmp: ico_collection_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-158) · [Адаптер LMX: image.lm2:66677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66677)

- [`image\lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L72085)

  используйте это, чтобы снова очистить профиль после его заполнения

  **Форма вызова [`lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L72085):**

  ```lm2
  image\lodepng\lodepng_clear_icc(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3326)

  Источник: [lodepng.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074) · [lodepng.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_d39ce62e93cd2cf2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:789 (lodepng: lodepng_clear_icc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-789) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

- [`image\lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L71412)

  Вычислить CRC32 buffer

  **Форма вызова [`lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L71412):**

  ```lm2
  image\lodepng\lodepng_crc32(input_buf input_len)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2650)

  Источник: [lodepng.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1111) · [Адаптер LMX: image.lm2:71404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71404) · [lodepng.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:71404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71404)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4cc25f757019495a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1112 (lodepng: lodepng_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1112) · [Адаптер LMX: image.lm2:71404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71404)

- [`image\lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L72109)

  function инициализации, очистки и копирования для использования с этой структурой

  **Форма вызова [`lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L72109):**

  ```lm2
  image\lodepng\lodepng_info_init(input_info)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3357)

  Источник: [lodepng.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-772) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074) · [lodepng.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-773) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ba40e23a73f71ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:773 (lodepng: lodepng_info_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-773) · [Адаптер LMX: image.lm2:72074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72074)

- [`image\lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L71989)

  Прочтите заголовок PNG, но не сами данные. Это возвращает только ту информацию, которая находится в фрагменте IHDR PNG, например ширину, высоту и type цвета. Информация помещается в field info_png LodePNGState.

  **Форма вызова [`lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L71989):**

  ```lm2
  image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4403)

  Источник: [lodepng.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-988) · [Адаптер LMX: image.lm2:71974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71974) · [lodepng.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-993) · [Адаптер LMX: image.lm2:71974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71974)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_3b6e607ec23b22e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:993 (lodepng: lodepng_inspect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-993) · [Адаптер LMX: image.lm2:71974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71974)

- [`image\lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L71532)

  заменяет, если существует

  **Форма вызова [`lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L71532):**

  ```lm2
  image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3298)

  Источник: [lodepng.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-787) · [Адаптер LMX: image.lm2:71520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71520) · [lodepng.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-788) · [Адаптер LMX: image.lm2:71520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71520)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a2bd5d6cc416f4a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:788 (lodepng: lodepng_set_icc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-788) · [Адаптер LMX: image.lm2:71520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-71520)

- [`image\lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L72125)

  function инициализации, очистки и копирования для использования с этой структурой

  **Фрагмент исходного примера:**

  ```c
  unsigned width, height;
  unsigned char* png = 0;
  size_t pngsize;
  LodePNGState state;

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_load_file(&png, &pngsize, filename);
  if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  free(png);
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L72125):**

  ```lm2
  image\lodepng\lodepng_state_init(input_state)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:5644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5644)

  Источник: [lodepng.h:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-971) · [Адаптер LMX: image.lm2:72114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72114) · [lodepng.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:72114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72114)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_30e20f4112017807).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:972 (lodepng: lodepng_state_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:72114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72114)

- [`image\njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L72537)

  njGetHeight: Возвращает высоту (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetHeight() не определен.

  **Форма вызова [`njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L72537):**

  ```lm2
  image\nanojpeg\njGetHeight()
  ```

  <a id="worked-capi_37f50cffca86a3bb"></a>
  **Пример на LMX · `njGetHeight`**

  Сравним результат `njGetHeight` с порогом 16, включая саму границу.

  ```lm2
  int: measured := image\nanojpeg\njGetHeight()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [nanojpeg.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-912)

  Источник: [nanojpeg.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-144) · [nanojpeg.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-146)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_37f50cffca86a3bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njGetImage`](../../docs/core_catalog/bindings/image.lm2#L72570)

  njGetImage: возвращает декодированные данные изображения. Возвращает pointer на последнее изображение. Расположение memory побайтовое, сверху вниз, без каких-либо дополнений между строками. Пиксели цветных изображений будут храниться в виде трех последовательных byte для красного, зеленого и синего каналов. Таким образом, этот format данных совместим с format файлов PGM или PPM и texture format OpenGL GL_LUMINANCE8 или GL_RGB8. Если njDecode() завершился неудачно, результат njGetImage() не определен.

  **Форма вызова [`njGetImage`](../../docs/core_catalog/bindings/image.lm2#L72570):**

  ```lm2
  image\nanojpeg\njGetImage()
  ```

  **Реализация C:** [nanojpeg.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-914)

  Источник: [nanojpeg.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-153) · [nanojpeg.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_837502caa5cd4d3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L72551)

  njGetWidth: Возвращает ширину (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

  **Форма вызова [`njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L72551):**

  ```lm2
  image\nanojpeg\njGetWidth()
  ```

  **Реализация C:** [nanojpeg.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-911)

  Источник: [nanojpeg.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-140) · [nanojpeg.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_ce856e10ad48ded1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njInit`](../../docs/core_catalog/bindings/image.lm2#L72586)

  njInit: инициализировать NanoJPEG. По соображениям безопасности ее следует вызывать хотя бы один раз перед использованием любой другой function NanoJPEG.

  **Форма вызова [`njInit`](../../docs/core_catalog/bindings/image.lm2#L72586):**

  ```lm2
  image\nanojpeg\njInit()
  ```

  **Реализация C:** [nanojpeg.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-869)

  Источник: [nanojpeg.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-127) · [nanojpeg.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_c0e83c8c0708b7a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

  <a id="scenario-more_systems_jpeg_gray"></a>
  **Декодировать серое изображение JPEG**

  Откроем из памяти JPEG размером 8 × 8 с постоянной яркостью 128. Для серого изображения декодер выдаёт один байт на пиксель.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_nanojpeg.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsJpegGray:
      return: int
      run:
          image\nanojpeg\njInit()
          Standard\assert(image\nanojpeg\njDecode(@SystemsFixtures\jpeg[0] length(SystemsFixtures\jpeg)) = NanojpegNative\NJ_OK())
          Standard\assert(image\nanojpeg\njGetWidth() = 8 && image\nanojpeg\njGetHeight() = 8 && image\nanojpeg\njIsColor() = 0)
          Standard\assert(image\nanojpeg\njGetImageSize() = 64)
          @uchar: pixels := image\nanojpeg\njGetImage()
          Standard\assert(pixels != 0)
          int: i := 0
          while: i < 64
              Standard\assert(pixels[i] = 128)
              i += 1
          image\nanojpeg\njDone()
          Standard\puts("JPEG: 8x8 grey, all pixels = 128")
          return: 0
  ```

  Размер результата — 64 байта, каждый равен 128. Завершение работы освобождает внутреннее изображение декодера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_gray.lm3&lang=ru&ref=main#line-1)

- [`image\spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L67104)

  **Фрагмент исходного примера:**

  ```c
  int ret = 0;
  spng_ctx *ctx = NULL;
  struct spng_ihdr ihdr = {0}; /* zero-initialize to set valid defaults */

  /* Creating an encoder context requires a flag */
  ctx = spng_ctx_new(SPNG_CTX_ENCODER);

  /* Encode to internal buffer managed by the library */
  spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

  /* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

  /* Set image properties, this determines the destination image format */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L67104):**

  ```lm2
  image\libspng\spng_ctx_new(input_flags)
  ```

  **Реализация C:** [spng.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4878)

  Источник: [spng.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:67099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67099) · [example.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-14)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_392bf2aedb4d1f23).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:442 (libspng: spng_ctx_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-442) · [Адаптер LMX: image.lm2:67099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67099)

  <a id="scenario-more_systems_spng_decode"></a>
  **Рассчитать буфер и декодировать PNG через libspng**

  Привяжем к контексту PNG из двух пикселей и запросим размер результата в RGBA8. Число 8 в RGBA8 означает восемь бит на канал.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_libspng.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsSpngDecode:
      return: int
      run:
          @image\libspng\spng_ctx: context := image\libspng\spng_ctx_new(0)
          Standard\assert(context != 0)
          Standard\assert(image\libspng\spng_set_png_buffer(context @SystemsFixtures\png[0] length(SystemsFixtures\png)) = 0)
          size_t: size := 0
          Standard\assert(image\libspng\spng_decoded_image_size(context SpngNative\SPNG_FMT_RGBA8() @size) = 0 && size = 8)
          [8]uchar: pixels
          []uchar: expected := [255 0 0 255 0 255 0 128]
          Standard\assert(image\libspng\spng_decode_image(context @pixels[0] 8 SpngNative\SPNG_FMT_RGBA8() 0) = 0)
          Standard\assert(Standard\memcmp(@pixels[0] @expected[0] 8) = 0)
          image\libspng\spng_ctx_free(context)
          Standard\puts("libspng: 8 RGBA bytes decoded")
          return: 0
  ```

  Нужно восемь байтов. Декодирование сохраняет прозрачность зелёного пикселя и все остальные каналы; контекст освобождается отдельно от буфера приложения.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.lm3&lang=ru&ref=main#line-1)

- [`image\spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L67777)

  **Форма вызова [`spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L67777):**

  ```lm2
  image\libspng\spng_ctx_new2(input_alloc input_flags)
  ```

  **Реализация C:** [spng.c:4891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4891)

  Источник: [spng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:67770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67770) · [spng.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:67770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67770)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_88061e21f91406c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:443 (libspng: spng_ctx_new2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-443) · [Адаптер LMX: image.lm2:67770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67770)

- [`image\spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67461)

  **Фрагмент исходного примера:**

  ```c

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  if(ret)
  {
      printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67461):**

  ```lm2
  image\libspng\spng_get_ihdr(input_ctx input_ihdr)
  ```

  **Реализация C:** [spng.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5373)

  Источник: [spng.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:67454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454) · [example.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4a54a57ee691bae0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:484 (libspng: spng_get_ihdr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-484) · [Адаптер LMX: image.lm2:67454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454)

- [`image\spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L67701)

  **Форма вызова [`spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L67701):**

  ```lm2
  image\libspng\spng_get_image_limits(input_ctx input_width input_height)
  ```

  **Реализация C:** [spng.c:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5150)

  Источник: [spng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:67692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67692) · [spng.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:67692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67692)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cec89e3e64ed8afe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:453 (libspng: spng_get_image_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-453) · [Адаптер LMX: image.lm2:67692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67692)

- [`image\spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L67480)

  Официальные расширения

  **Форма вызова [`spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L67480):**

  ```lm2
  image\libspng\spng_get_offs(input_ctx input_offs)
  ```

  **Реализация C:** [spng.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5586)

  Источник: [spng.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-502) · [Адаптер LMX: image.lm2:67472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472) · [spng.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:67472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4215e13185174e81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:503 (libspng: spng_get_offs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:67472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)

- [`image\spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L67204)

  **Форма вызова [`spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L67204):**

  ```lm2
  image\libspng\spng_get_option(input_ctx input_option input_value)
  ```

  **Реализация C:** [spng.c:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5285)

  Источник: [spng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:67195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67195) · [spng.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:67195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67195)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_628c2043a9864fdc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:461 (libspng: spng_get_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-461) · [Адаптер LMX: image.lm2:67195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67195)

- [`image\spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L67517)

  **Фрагмент исходного примера:**

  ```c
         "filter method: %u\n"
         "interlace method: %u\n",
         ihdr.compression_method, ihdr.filter_method, ihdr.interlace_method);

  struct spng_plte plte = {0};
  ret = spng_get_plte(ctx, &plte);

  if(ret && ret != SPNG_ECHUNKAVAIL)
  {
      printf("spng_get_plte() error: %s\n", spng_strerror(ret));
      goto error;
  }

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L67517):**

  ```lm2
  image\libspng\spng_get_plte(input_ctx input_plte)
  ```

  **Реализация C:** [spng.c:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5385)

  Источник: [spng.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:67510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510) · [example.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-140)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ea9cdf54a47dfa65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:485 (libspng: spng_get_plte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:67510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)

- [`image\spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67311)

  **Фрагмент исходного примера:**

  ```c

  size_t png_size;
  void *png_buf = NULL;

  /* Get the internal buffer of the finished PNG */
  png_buf = spng_get_png_buffer(ctx, &png_size, &ret);

  if(png_buf == NULL)
  {
      printf("spng_get_png_buffer() error: %s\n", spng_strerror(ret));
  }

  /* User owns the buffer after a successful call */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67311):**

  ```lm2
  image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
  ```

  **Реализация C:** [spng.c:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5113)

  Источник: [spng.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:67302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67302) · [example.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c452e85c0ac33785).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:450 (libspng: spng_get_png_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-450) · [Адаптер LMX: image.lm2:67302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67302)

- [`image\spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L67536)

  Кодировать/декодировать

  **Фрагмент исходного примера:**

  ```c

  struct spng_row_info row_info = {0};

  do
  {
      ret = spng_get_row_info(ctx, &row_info);
      if(ret) break;

      ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
  }
  while(!ret);

  if(ret != SPNG_EOI)
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L67536):**

  ```lm2
  image\libspng\spng_get_row_info(input_ctx input_row_info)
  ```

  **Реализация C:** [spng.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4009)

  Источник: [spng.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-473) · [Адаптер LMX: image.lm2:67528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528) · [spng.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:67528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e04feba715e4063b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:474 (libspng: spng_get_row_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:67528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67528)

- [`image\spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L67218)

  **Фрагмент исходного примера:**

  ```c
      printf("spng_ctx_new() failed\n");
      goto error;
  }

  /* Ignore and don't calculate chunk CRC's */
  spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

  /* Set memory usage limits for storing standard and unknown chunks,
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L67218):**

  ```lm2
  image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
  ```

  **Реализация C:** [spng.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5182)

  Источник: [spng.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:67209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67209) · [example.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-107)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_3dbde7db46bafc02).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:458 (libspng: spng_set_crc_action)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:67209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67209)

- [`image\spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67467)

  **Фрагмент исходного примера:**

  ```c
  ihdr.height = height;
  ihdr.color_type = color_type;
  ihdr.bit_depth = bit_depth;
  /* Valid color type, bit depth combinations: https://www.w3.org/TR/2003/REC-PNG-20031110/#table111 */

  spng_set_ihdr(ctx, &ihdr);

  /* When encoding fmt is the source format */
  /* SPNG_FMT_PNG is a special value that matches the format in ihdr */
  fmt = SPNG_FMT_PNG;

  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67467):**

  ```lm2
  image\libspng\spng_set_ihdr(input_ctx input_ihdr)
  ```

  **Реализация C:** [spng.c:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5604)

  Источник: [spng.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:67454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454) · [example.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_f0c3d40e83d63d10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:507 (libspng: spng_set_ihdr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:67454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67454)

- [`image\spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L67753)

  **Форма вызова [`spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L67753):**

  ```lm2
  image\libspng\spng_set_image_limits(input_ctx input_width input_height)
  ```

  **Реализация C:** [spng.c:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5138)

  Источник: [spng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:67744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67744) · [spng.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:67744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67744)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cce390d3e476e845).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:452 (libspng: spng_set_image_limits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:67744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67744)

- [`image\spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L67487)

  Официальные расширения

  **Форма вызова [`spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L67487):**

  ```lm2
  image\libspng\spng_set_offs(input_ctx input_offs)
  ```

  **Реализация C:** [spng.c:6011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6011)

  Источник: [spng.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-525) · [Адаптер LMX: image.lm2:67472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472) · [spng.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:67472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_1faf385647f51d00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:526 (libspng: spng_set_offs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:67472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67472)

- [`image\spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L67190)

  **Фрагмент исходного примера:**

  ```c

  /* Creating an encoder context requires a flag */
  ctx = spng_ctx_new(SPNG_CTX_ENCODER);

  /* Encode to internal buffer managed by the library */
  spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

  /* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

  /* Set image properties, this determines the destination image format */
  ihdr.width = width;
  ihdr.height = height;
  ihdr.color_type = color_type;
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L67190):**

  ```lm2
  image\libspng\spng_set_option(input_ctx input_option input_value)
  ```

  **Реализация C:** [spng.c:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5198)

  Источник: [spng.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:67181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67181) · [example.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-17)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9f4f202d67e4017f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:460 (libspng: spng_set_option)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-460) · [Адаптер LMX: image.lm2:67181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67181)

- [`image\spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L67523)

  **Форма вызова [`spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L67523):**

  ```lm2
  image\libspng\spng_set_plte(input_ctx input_plte)
  ```

  **Реализация C:** [spng.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5621)

  Источник: [spng.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:67510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510) · [spng.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:67510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_67e9e850aeea4636).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:508 (libspng: spng_set_plte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-508) · [Адаптер LMX: image.lm2:67510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67510)

- [`image\spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67118)

  **Форма вызова [`spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67118):**

  ```lm2
  image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
  ```

  **Реализация C:** [spng.c:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5048)

  Источник: [spng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:67109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67109) · [spng.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:67109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67109)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_552c6bea3d2b8eb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:446 (libspng: spng_set_png_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:67109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67109)

- [`image\spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L67244)

  **Фрагмент исходного примера:**

  ```c
     this is important when reading untrusted files! */
  size_t limit = 1024 * 1024 * 64;
  spng_set_chunk_limits(ctx, limit, limit);

  /* Set source PNG */
  spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

  struct spng_ihdr ihdr;
  ret = spng_get_ihdr(ctx, &ihdr);

  if(ret)
  {
      printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L67244):**

  ```lm2
  image\libspng\spng_set_png_file(input_ctx input_file)
  ```

  **Реализация C:** [spng.c:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5104)

  Источник: [spng.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:67237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67237) · [example.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_134d31867d5e71c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:448 (libspng: spng_set_png_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-448) · [Адаптер LMX: image.lm2:67237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67237)

- [`image\spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L67339)

  **Форма вызова [`spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L67339):**

  ```lm2
  image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
  ```

  **Реализация C:** [spng.c:5068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5068)

  Источник: [spng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:67330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67330) · [spng.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:67330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67330)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e907cbd398cc104f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:447 (libspng: spng_set_png_stream)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:67330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67330)

- [`image\spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L67786)

  **Форма вызова [`spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L67786):**

  ```lm2
  image\libspng\spng_version_string()
  ```

  **Реализация C:** [spng.c:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6137)

  Источник: [spng.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:67781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67781)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d9df1417cdd8fcdb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:531 (libspng: spng_version_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-531) · [Адаптер LMX: image.lm2:67781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67781)

- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L77624)

  эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF.

  **Форма вызова [`stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L77624):**

  ```lm2
  image\stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF. Вывод: - lexer->token - это token ID, который является code point Unicode для одного token char, < 0 для многосимвольного или eof или ошибки - lexer->real_number — это константа double для CLEX_floatlit или CLEX_intlit, если STB_C_LEX_INTEGERS_AS_DOUBLES — lexer->int_number — integer константа для CLEX_intlit, если !STB_C_LEX_INTEGERS_AS_DOUBLES, или символ для CLEX_charlit - lexer->string — это string, завершающаяся 0, для CLEX_dqstring или CLEX_sqstring или CLEX_id — lexer->string_len — длина lexer->string в byte

  </details>

  **Реализация в заголовке:** [stb_c_lexer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-308) · [Адаптер LMX: image.lm2:77612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77612)

  Источник: [stb_c_lexer.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-164) · [Адаптер LMX: image.lm2:77612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77612) · [stb_c_lexer.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:77612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4b76c15cc15e2fe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L78959)

  эта function инициализирует structure 'lexer'. Входные данные: - input_stream указывает на файл для анализа, загруженный в memory - input_stream_end указывает на конец файла или NULL, если вы используете 0-for-EOF - string_store  - storage, которое лексер может использовать для хранения проанализированных string. и идентификаторы — store_length — длина этого storage

  **Форма вызова [`stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L78959):**

  ```lm2
  image\stb\stb_c_lexer_get_token(input_lexer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание: если input_stream_end — это NULL, то входная string должна заканчиваться NUL, и разрешено использовать STB_C_LEX_USE_STDLIB для анализа чисел. Если вы хотите использовать не-NULL input_stream_end, STB_C_LEX_USE_STDLIB , необходимо установить значение N, иначе библиотека просто вернет ошибки синтаксического анализа.

  </details>

  **Реализация в заголовке:** [stb_c_lexer.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:78951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78951)

  Источник: [stb_c_lexer.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-151) · [Адаптер LMX: image.lm2:78951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78951) · [stb_c_lexer.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:78951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1afa0594bb19df85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L77659)

  function API

  **Форма вызова [`stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L77659):**

  ```lm2
  image\stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
  ```

  **Реализация в заголовке:** [stb_c_lexer.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-298) · [Адаптер LMX: image.lm2:77646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646)

  Источник: [stb_c_lexer.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-297) · [Адаптер LMX: image.lm2:77646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646) · [stb_c_lexer.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-150) · [Адаптер LMX: image.lm2:77646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77646)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_66dcdec71640afa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Пример на LMX · `njGetWidth`

После `njInit` успешно прочитаем JPEG размером 16 × 8. Найдём горизонтальную координату границы между половинами изображения.

```lm2
ImageCentre:
    return: int
    run:
        int: width := image\nanojpeg\njGetWidth()
        return: width / 2
```

Декодер сообщает ширину 16. Правая половина начинается со столбца 8 при отсчёте от нуля.

[`njGetWidth`](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_ce856e10ad48ded1) · [Исходные данные](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L43) · [Проверка вызова](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L55)

**Практические примеры**

- [Декодировать серое изображение JPEG](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#scenario-more_systems_jpeg_gray)

<a id="family-utilities-source"></a>
### Сборка текста из включаемых фрагментов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Входной текст, массив фрагментов с их количеством или исходный файл. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Вставляемый текст, каталог включаемых файлов и имя исходника для директив строк. |
| `error` | Буфер сообщения об ошибке. |

- [`image\stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L76733)

  Загрузите файл 'filename' и выполните обработку включения string в нем. обратите внимание, что 'filename' открывается напрямую; 'path_to_includes' не используется. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L76733):**

  ```lm2
  image\stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
  ```

  **Реализация в заголовке:** [stb_include.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-361) · [Адаптер LMX: image.lm2:76720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76720)

  Источник: [stb_include.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-76) · [Адаптер LMX: image.lm2:76720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76720) · [stb_include.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-78) · [Адаптер LMX: image.lm2:76720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76720)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_10bb9e9335d8c255).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L76752)

  Выполните обработку включения string 'str'. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L76752):**

  ```lm2
  image\stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  <a id="worked-capi_c5643ba4d958ca38"></a>
  **Пример на LMX · `stb_include_string`**

  Сохраним адрес, возвращённый `stb_include_string`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := image\stb\stb_include_string(str inject path_to_includes filename_for_line_directive givenError)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [stb_include.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-266) · [Адаптер LMX: image.lm2:76738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76738)

  Источник: [stb_include.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-70) · [Адаптер LMX: image.lm2:76738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76738) · [stb_include.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-71) · [Адаптер LMX: image.lm2:76738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c5643ba4d958ca38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L76977)

  Объедините string 'strs' и выполните обработку включения результата. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L76977):**

  ```lm2
  image\stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  **Реализация в заголовке:** [stb_include.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:76960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76960)

  Источник: [stb_include.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-73) · [Адаптер LMX: image.lm2:76960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76960) · [stb_include.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:76960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8d28245e2bee953e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-utilities-info"></a>
### Формат изображения и выбор значка

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `filename`, `f`, `buffer`, `len`, `clbk`, `user` | Источник изображения: файл, ограниченный буфер или обработчики чтения с пользовательскими данными. |
| `x`, `y`, `comp` | Выходные ширина, высота и число каналов при чтении сведений об изображении. |
| `ico`, `width`, `height` | Контейнер значков и требуемый размер для выбора подходящего изображения. |

- [`image\ico_find`](../../docs/core_catalog/bindings/image.lm2#L66717)

  Находит ближайший BMP в коллекции ICO.

  **Форма вызова [`ico_find`](../../docs/core_catalog/bindings/image.lm2#L66717):**

  ```lm2
  image\libnsbmp\ico_find(input_ico input_width input_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function находит BMP с размерами, максимально близкими к указанному набору, среди изображений в коллекции.

  экспортированный интерфейс, описанный в libnsbmp.h

  </details>

  **Реализация C:** [libnsbmp.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1352)

  Источник: [libnsbmp.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1351) · [libnsbmp.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:66707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66707)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f7586062245cbde5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Исходник C: libnsbmp.h:232 (libnsbmp: ico_find)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:66707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66707)

- [`image\stbi_info`](../../docs/core_catalog/bindings/image.lm2#L76993)

  **Форма вызова [`stbi_info`](../../docs/core_catalog/bindings/image.lm2#L76993):**

  ```lm2
  image\stb\stbi_info(input_filename input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7449) · [Адаптер LMX: image.lm2:76982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76982)

  Источник: [stb_image.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:76982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76982)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_924ba7fe92dcc409).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:564 (stb: stbi_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-564) · [Адаптер LMX: image.lm2:76982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76982)

- [`image\stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L76522)

  **Форма вызова [`stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L76522):**

  ```lm2
  image\stb\stbi_info2(input_filename)
  ```

  **Реализация в заголовке:** [stb_image.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7470) · [Адаптер LMX: image.lm2:76517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76517)

  Источник: [stb_image.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:76517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76517)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8ffb8d0cef572122).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:553 (stb: stbi_info2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-553) · [Адаптер LMX: image.lm2:76517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76517)

- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77846)

  **Форма вызова [`stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77846):**

  ```lm2
  image\stb\stbi_info2_from_callbacks(input_clbk input_user)
  ```

  **Реализация в заголовке:** [stb_image.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7542) · [Адаптер LMX: image.lm2:77839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77839)

  Источник: [stb_image.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:77839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ed6f87da2f145640).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:550 (stb: stbi_info2_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-550) · [Адаптер LMX: image.lm2:77839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77839)

- [`image\stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L78897)

  **Форма вызова [`stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L78897):**

  ```lm2
  image\stb\stbi_info2_from_file(input_f)
  ```

  **Реализация в заголовке:** [stb_image.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7484) · [Адаптер LMX: image.lm2:78892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78892)

  Источник: [stb_image.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:78892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78892)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0965de590fb48fb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:554 (stb: stbi_info2_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-554) · [Адаптер LMX: image.lm2:78892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78892)

- [`image\stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77951)

  **Форма вызова [`stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77951):**

  ```lm2
  image\stb\stbi_info2_from_memory(input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_image.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7535) · [Адаптер LMX: image.lm2:77944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77944)

  Источник: [stb_image.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:77944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77944) · [stb_image.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:77944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_208e4a6c1cac3d19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:549 (stb: stbi_info2_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-549) · [Адаптер LMX: image.lm2:77944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77944)

- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77864)

  **Форма вызова [`stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77864):**

  ```lm2
  image\stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7525) · [Адаптер LMX: image.lm2:77851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77851)

  Источник: [stb_image.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:77851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77851)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9c7079c3f82437d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:559 (stb: stbi_info_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:77851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77851)

- [`image\stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L77175)

  **Форма вызова [`stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L77175):**

  ```lm2
  image\stb\stbi_info_from_file(input_f input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7459) · [Адаптер LMX: image.lm2:77164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77164)

  Источник: [stb_image.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-565) · [Адаптер LMX: image.lm2:77164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77164)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_70315afc7cd80d80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:565 (stb: stbi_info_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-565) · [Адаптер LMX: image.lm2:77164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77164)

- [`image\stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77970)

  получить размеры и компоненты изображения без полного декодирования (старый API)

  **Форма вызова [`stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77970):**

  ```lm2
  image\stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
  ```

  **Реализация в заголовке:** [stb_image.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7518) · [Адаптер LMX: image.lm2:77956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77956)

  Источник: [stb_image.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-557) · [Адаптер LMX: image.lm2:77956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77956) · [stb_image.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:77956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_12797a4bed6a8c3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:558 (stb: stbi_info_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-558) · [Адаптер LMX: image.lm2:77956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77956)

- [`image\stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L76508)

  **Форма вызова [`stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L76508):**

  ```lm2
  image\stb\stbi_is_16_bit(input_filename)
  ```

  **Реализация в заголовке:** [stb_image.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7495) · [Адаптер LMX: image.lm2:76503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76503)

  Источник: [stb_image.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-566) · [Адаптер LMX: image.lm2:76503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3889ece2565c1dea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:566 (stb: stbi_is_16_bit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-566) · [Адаптер LMX: image.lm2:76503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76503)

- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77829)

  **Форма вызова [`stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77829):**

  ```lm2
  image\stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
  ```

  **Реализация в заголовке:** [stb_image.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7558) · [Адаптер LMX: image.lm2:77822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77822)

  Источник: [stb_image.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:77822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d373e22fe50229ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:561 (stb: stbi_is_16_bit_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-561) · [Адаптер LMX: image.lm2:77822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77822)

- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L78883)

  **Форма вызова [`stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L78883):**

  ```lm2
  image\stb\stbi_is_16_bit_from_file(input_f)
  ```

  **Реализация в заголовке:** [stb_image.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7505) · [Адаптер LMX: image.lm2:78878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78878)

  Источник: [stb_image.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-567) · [Адаптер LMX: image.lm2:78878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6360e5466c592f45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:567 (stb: stbi_is_16_bit_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-567) · [Адаптер LMX: image.lm2:78878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78878)

- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77934)

  **Форма вызова [`stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77934):**

  ```lm2
  image\stb\stbi_is_16_bit_from_memory(input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_image.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7549) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927)

  Источник: [stb_image.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927) · [stb_image.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8bff1819179428f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:560 (stb: stbi_is_16_bit_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-560) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927)

- [`image\stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L76513)

  **Форма вызова [`stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L76513):**

  ```lm2
  image\stb\stbi_is_hdr(input_filename)
  ```

  <a id="worked-capi_5957a98128561320"></a>
  **Пример на LMX · `stbi_is_hdr`**

  Сохраним ответ `stbi_is_hdr` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  int: flag := image\stb\stbi_is_hdr(filename)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [stb_image.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1592) · [Адаптер LMX: image.lm2:76503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76503)

  Источник: [stb_image.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:76503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5957a98128561320).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:523 (stb: stbi_is_hdr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:76503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76503)

- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77835)

  **Форма вызова [`stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L77835):**

  ```lm2
  image\stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
  ```

  **Реализация в заголовке:** [stb_image.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1619) · [Адаптер LMX: image.lm2:77822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77822)

  Источник: [stb_image.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:77822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b9b91bed27dff0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:520 (stb: stbi_is_hdr_from_callbacks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-520) · [Адаптер LMX: image.lm2:77822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77822)

- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L78888)

  **Форма вызова [`stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L78888):**

  ```lm2
  image\stb\stbi_is_hdr_from_file(input_f)
  ```

  **Реализация в заголовке:** [stb_image.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1603) · [Адаптер LMX: image.lm2:78878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78878)

  Источник: [stb_image.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-524) · [Адаптер LMX: image.lm2:78878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_aab5484293591037).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:524 (stb: stbi_is_hdr_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-524) · [Адаптер LMX: image.lm2:78878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78878)

- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77940)

  **Форма вызова [`stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L77940):**

  ```lm2
  image\stb\stbi_is_hdr_from_memory(input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_image.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1578) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927)

  Источник: [stb_image.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927) · [stb_image.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b38869fa315f23e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Исходник C: stb_image.h:521 (stb: stbi_is_hdr_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-521) · [Адаптер LMX: image.lm2:77927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77927)

<a id="example-capi_f7586062245cbde5"></a>
#### Пример на LMX · `ico_find`

Файл значков ICO содержит изображения 16 × 16 и 32 × 32. Выберем значок для области 32 × 32.

```lm2
SelectIcon:
    @image\libnsbmp\ico_collection: icons
    return: @image\libnsbmp\bmp_image
    run:
        uint16_t: width := 32
        uint16_t: height := 32
        return: image\libnsbmp\ico_find(icons width height)
```

Функция возвращает указатель на подходящее изображение внутри коллекции. Оставьте коллекцию и исходные байты доступными до конца работы со значком.

[`ico_find`](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f7586062245cbde5) · [Исходные данные](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L63) · [Проверка вызова](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L90)

**Практические примеры**

- [Декодировать пиксель BMP в RGBA](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#scenario-more_data_nsbmp_pixel)

<a id="family-utilities-keys"></a>
### Ключи строк

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `n` | Число, из которого строится строка test_<n>. Результат лежит в общей памяти функции и заменяется следующим вызовом. |

- [`image\strkey`](../../docs/core_catalog/bindings/image.lm2#L76656)

  **Форма вызова [`strkey`](../../docs/core_catalog/bindings/image.lm2#L76656):**

  ```lm2
  image\stb\strkey(input_n)
  ```

  <a id="worked-capi_106a58ff7d7712fd"></a>
  **Пример на LMX · `strkey`**

  Сохраним адрес, возвращённый `strkey`, и проверим его перед обращением к данным.

  ```lm2
  @char: address := image\stb\strkey(n)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация в заголовке:** [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:76651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76651)

  Источник: [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:76651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76651) · [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672) · [Адаптер LMX: image.lm2:76651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_106a58ff7d7712fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
