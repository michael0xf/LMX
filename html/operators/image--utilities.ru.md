# Контексты, память и диагностика

Контексты, память и диагностика — библиотеки cute_png, LibNSBMP, libspng, libwebp, LodePNG, NanoJPEG и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L77065) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2337) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67588) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71783) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| NanoJPEG | [Справка](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73183) | Декодирование baseline JPEG в буферы библиотеки. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L68633) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| LibNSBMP | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L67081) | Анализ BMP и ICO, выбор ближайшего размера значка и декодирование через предоставленные приложением обработчики растровых изображений. |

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

- [`image\hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L77919)

  описание см. в документации выше

  **Форма вызова [`hexwave_change`](../../docs/core_catalog/bindings/image.lm2#L77919):**

  ```lm2
  image\stb\hexwave_change(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_hexwave.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-287)

  Источник: [stb_hexwave.h:242](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L242) · [stb_hexwave.h:249](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9ffe55bb7492a493).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L77929)

  user_buffer: передать тот же parameter, что и в hexwave_init.

  **Форма вызова [`hexwave_create`](../../docs/core_catalog/bindings/image.lm2#L77929):**

  ```lm2
  image\stb\hexwave_create(input_hex input_reflect input_peak_time input_half_height input_zero_wait)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_hexwave.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-297)

  Источник: [stb_hexwave.h:239](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L239) · [stb_hexwave.h:241](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_612c5e95808b5b36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L77832)

  buffer должен быть NULL или 4*(ширина*(oversample+1)*2 +

  **Форма вызова [`hexwave_init`](../../docs/core_catalog/bindings/image.lm2#L77832):**

  ```lm2
  image\stb\hexwave_init(input_width input_oversample input_user_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_hexwave.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-557)

  Источник: [stb_hexwave.h:556](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L556) · [stb_hexwave.h:228](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L228)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_bb1dbabe2b2e2978).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L79616)

  ширина: размер BLEP, из 4..64, больше работает медленнее и больше memory, но меньше псевдонимов. Передискретизация: 2+, количество позиций подвыборки, больший размер использует больше memory, но меньше шума 16*width*(oversample+1) byte, должен оставаться выделенным, пока библиотека технически, для этого требуется только: 8*( ширина * (передискретизация + 1)) + 8*((ширина * передискретизация) + 1) byte

  **Форма вызова [`hexwave_shutdown`](../../docs/core_catalog/bindings/image.lm2#L79616):**

  ```lm2
  image\stb\hexwave_shutdown(input_user_buffer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_hexwave.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-546)

  Источник: [stb_hexwave.h:229](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L229) · [stb_hexwave.h:238](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_91d4e43789850ccd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L78314)

  см. документы

  **Форма вызова [`hexwave_generate_samples`](../../docs/core_catalog/bindings/image.lm2#L78314):**

  ```lm2
  image\stb\hexwave_generate_samples(input_output input_num_samples input_hex input_freq)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_hexwave.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_hexwave.h&lang=ru#line-418)

  Источник: [stb_hexwave.h:250](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L250) · [stb_hexwave.h:252](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_hexwave.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_16f4cf6b52e69e2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-utilities-arithmetic"></a>
### Целочисленные вычисления и шум

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `value_to_be_divided`, `value_to_divide_by` | Делимое и делитель. Суффиксы floor/ceil/trunc выбирают направление округления частного и согласованный с ним остаток. |

- [`image\stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L77340)

  **Форма вызова [`stb_div_eucl`](../../docs/core_catalog/bindings/image.lm2#L77340):**

  ```lm2
  image\stb\stb_div_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_divide.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-115)

  Источник: [stb_divide.h:83](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6da1feb467611d74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L77346)

  **Форма вызова [`stb_div_floor`](../../docs/core_catalog/bindings/image.lm2#L77346):**

  ```lm2
  image\stb\stb_div_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_divide.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-106)

  Источник: [stb_divide.h:82](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_39ab95dbb7d5c659).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L77352)

  **Форма вызова [`stb_div_trunc`](../../docs/core_catalog/bindings/image.lm2#L77352):**

  ```lm2
  image\stb\stb_div_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_divide.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-101)

  Источник: [stb_divide.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_39e65f8f6d8fb969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L77358)

  **Форма вызова [`stb_mod_eucl`](../../docs/core_catalog/bindings/image.lm2#L77358):**

  ```lm2
  image\stb\stb_mod_eucl(input_value_to_be_divided input_value_to_divide_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_divide.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-138)

  Источник: [stb_divide.h:86](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fb06337e95c622d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L77364)

  **Форма вызова [`stb_mod_floor`](../../docs/core_catalog/bindings/image.lm2#L77364):**

  ```lm2
  image\stb\stb_mod_floor(input_value_to_be_divided input_value_to_divide_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_divide.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-129)

  Источник: [stb_divide.h:85](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cf6cf2931639ebc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L77370)

  **Форма вызова [`stb_mod_trunc`](../../docs/core_catalog/bindings/image.lm2#L77370):**

  ```lm2
  image\stb\stb_mod_trunc(input_value_to_be_divided input_value_to_divide_by)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_divide.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_divide.h&lang=ru#line-124)

  Источник: [stb_divide.h:84](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_divide.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5b1fcd9f44886e77).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="example-capi_6da1feb467611d74"></a>
#### Шаблон вызова: `image\stb_div_eucl`

Евклидово целочисленное деление с неотрицательным остатком.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        int: value_to_be_divided
        int: value_to_divide_by
        return: int
        run:
            return: image\stb_div_eucl(value_to_be_divided value_to_divide_by)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `value_to_be_divided` | `-7` — Signed dividend. |
| `value_to_divide_by` | `3` — Nonzero positive divisor. |

Проверка ожидает нативный результат: `-3`.

[Пример LMX](../../docs/core_catalog/bindings/base_stb.help.lm2#L56) · [Проверка LMX](../../docs/core_catalog/bindings/base_stb.help.lm2#L70)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-utilities-errors"></a>
### Сообщения об ошибках

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `err` | Код ошибки для spng_strerror. stbi_failure_reason не принимает аргументов и возвращает описание последнего отказа декодера. |

- [`image\spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L67606)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_strerror`](../../docs/core_catalog/bindings/image.lm2#L67606):**

  ```lm2
  image\libspng\spng_strerror(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:6041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6041)

  Источник: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_62a2bb3ea6e3219e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_strerror](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530)

- [`image\stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L79486)

  **Форма вызова [`stbi_failure_reason`](../../docs/core_catalog/bindings/image.lm2#L79486):**

  ```lm2
  image\stb\stbi_failure_reason()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [stb_image.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1033)

  Источник: [stb_image.h:530](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9faf0fed717456d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_failure_reason](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L530)

<a id="family-utilities-memory"></a>
### Память и завершение работы

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `ctx`, `state`, `bmp`, `ico`, `info` | Завершаемый контекст или описание изображения. |
| `p`, `ptr`, `img`, `retval_from_stbi_load` | Выделенная память для освобождения соответствующей библиотекой. |
| `size`, `sz`, `nelem` | Размер выделяемого блока или число элементов. |
| `file`, `line` | Место вызова для учёта выделений памяти. |

- [`image\WebPFree`](../../docs/core_catalog/bindings/image.lm2#L71102)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

  **Форма вызова [`WebPFree`](../../docs/core_catalog/bindings/image.lm2#L71102):**

  ```lm2
  image\libwebp\WebPFree(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-230)

  Источник: [types.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L86) · [types.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3cb9e938104f69fa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L71499)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-3-Clause AND LicenseRef-WebM-Patent-Grant. Пример не запускался (NOT_RUN).

  **Форма вызова [`WebPMalloc`](../../docs/core_catalog/bindings/image.lm2#L71499):**

  ```lm2
  image\libwebp\WebPMalloc(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [utils.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Futils%2Futils.c&lang=ru#line-226)

  Источник: [utils.c:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/utils/utils.c#L224) · [types.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libwebp/src/webp/types.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_07bd0548b060a900).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L67229)

  Завершите BMP перед уничтожением.

  **Форма вызова [`bmp_finalise`](../../docs/core_catalog/bindings/image.lm2#L67229):**

  ```lm2
  image\libnsbmp\bmp_finalise(input_bmp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libnsbmp.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1378)

  Источник: [libnsbmp.c:1377](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1377) · [libnsbmp.h:234](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_ddb85dd0680666f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_finalise](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L239)

- [`image\cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2594)

  **Форма вызова [`cp_free_indexed_png`](../../docs/core_catalog/bindings/image.lm2#L2594):**

  ```lm2
  image\cute_png\cp_free_indexed_png(input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_png.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1544)

  Источник: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_abf6533300e25000).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2568)

  **Форма вызова [`cp_free_png`](../../docs/core_catalog/bindings/image.lm2#L2568):**

  ```lm2
  image\cute_png\cp_free_png(input_img)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_png.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1352)

  Источник: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_4f6ded70ef9f9e9e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L67239)

  Завершите ICO перед уничтожением.

  **Форма вызова [`ico_finalise`](../../docs/core_catalog/bindings/image.lm2#L67239):**

  ```lm2
  image\libnsbmp\ico_finalise(input_ico)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libnsbmp.c:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1390)

  Источник: [libnsbmp.c:1389](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1389) · [libnsbmp.h:241](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_84657458d9a27d69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_finalise](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L246)

- [`image\lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72783)

  разрушает LodePNGInfo и переводит его в недопустимое состояние, снова требуя lodepng_info_init перед повторным использованием

  **Форма вызова [`lodepng_info_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72783):**

  ```lm2
  image\lodepng\lodepng_info_cleanup(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3404)

  Источник: [lodepng.h:774](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L774) · [lodepng.h:775](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ca76d96009c1d12e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_info_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775)

- [`image\lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72799)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_state_cleanup`](../../docs/core_catalog/bindings/image.lm2#L72799):**

  ```lm2
  image\lodepng\lodepng_state_cleanup(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:5656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5656)

  Источник: [lodepng.h:973](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L973) · [lodepng.h:974](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_6d79e94d0697cc07).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_state_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974)

- [`image\njDone`](../../docs/core_catalog/bindings/image.lm2#L73259)

  njDone: Деинициализировать NanoJPEG. Сбрасывает внутреннее состояние NanoJPEG и освобождает всю memory, выделенную NanoJPEG во время выполнения. После вызова njDone() все еще возможно декодировать другое изображение.

  **Форма вызова [`njDone`](../../docs/core_catalog/bindings/image.lm2#L73259):**

  ```lm2
  image\nanojpeg\njDone()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanojpeg.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-873)

  Источник: [nanojpeg.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L167) · [nanojpeg.c:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_7ebc52cc054eafed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L68317)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_ctx_free`](../../docs/core_catalog/bindings/image.lm2#L68317):**

  ```lm2
  image\libspng\spng_ctx_free(input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:4949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4949)

  Источник: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c6d7dccb26ef706d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_free](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444)

- [`image\stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L79602)

  Бесплатные возвратные значения stb_include_xxx

  **Форма вызова [`stb_include_free`](../../docs/core_catalog/bindings/image.lm2#L79602):**

  ```lm2
  image\stb\stb_include_free(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_include.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-108)

  Источник: [stb_include.h:80](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L80) · [stb_include.h:81](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L81)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2fc037672ca2e91b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L79471)

  **Форма вызова [`stb_leakcheck_calloc`](../../docs/core_catalog/bindings/image.lm2#L79471):**

  ```lm2
  image\stb\stb_leakcheck_calloc(input_nelem input_sz input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_leakcheck.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-53)

  Источник: [stb_leakcheck.h:158](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L158) · [stb_leakcheck.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a84a54298b712ddd).

  **По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L79525)

  **Форма вызова [`stb_leakcheck_dumpmem`](../../docs/core_catalog/bindings/image.lm2#L79525):**

  ```lm2
  image\stb\stb_leakcheck_dumpmem()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация в заголовке:** [stb_leakcheck.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-128)

  Источник: [stb_leakcheck.h:161](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3cbc31fd45903c4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L79534)

  **Форма вызова [`stb_leakcheck_free`](../../docs/core_catalog/bindings/image.lm2#L79534):**

  ```lm2
  image\stb\stb_leakcheck_free(input_ptr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_leakcheck.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-62)

  Источник: [stb_leakcheck.h:160](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L160) · [stb_leakcheck.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c2ebc08b984b8042).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L79455)

  **Форма вызова [`stb_leakcheck_malloc`](../../docs/core_catalog/bindings/image.lm2#L79455):**

  ```lm2
  image\stb\stb_leakcheck_malloc(input_sz input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_leakcheck.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-38)

  Источник: [stb_leakcheck.h:157](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L157) · [stb_leakcheck.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_07a8956af23d230e).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L78235)

  **Форма вызова [`stb_leakcheck_realloc`](../../docs/core_catalog/bindings/image.lm2#L78235):**

  ```lm2
  image\stb\stb_leakcheck_realloc(input_ptr input_sz input_file input_line)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_leakcheck.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_leakcheck.h&lang=ru#line-80)

  Источник: [stb_leakcheck.h:159](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_leakcheck.h#L159) · [stb_leakcheck.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_leakcheck.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe7effb7d0d8e951).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L79543)

  освободите загруженное изображение -- это всего лишь free()

  **Форма вызова [`stbi_image_free`](../../docs/core_catalog/bindings/image.lm2#L79543):**

  ```lm2
  image\stb\stbi_image_free(input_retval_from_stbi_load)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1164)

  Источник: [stb_image.h:532](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L532) · [stb_image.h:533](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9f0f827715e7044d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_image_free](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L533)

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

- [`image\bmp_create`](../../docs/core_catalog/bindings/image.lm2#L67133)

  Инициализирует растровое изображение, готовое к его анализу.

  **Результат:** BMP_OK в случае успеха или соответствующий error code.

  **Форма вызова [`bmp_create`](../../docs/core_catalog/bindings/image.lm2#L67133):**

  ```lm2
  image\libnsbmp\bmp_create(input_bmp input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libnsbmp.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1215)

  Источник: [libnsbmp.c:1213](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1213) · [libnsbmp.h:142](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_34ba4595c35d5d30).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: bmp_create](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L149)

- [`image\ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L67177)

  Инициализирует значок, готовый к анализу значка

  **Результат:** BMP_OK в случае успеха или соответствующий error code.

  **Форма вызова [`ico_collection_create`](../../docs/core_catalog/bindings/image.lm2#L67177):**

  ```lm2
  image\libnsbmp\ico_collection_create(input_ico input_callbacks)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libnsbmp.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1227)

  Источник: [libnsbmp.c:1225](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1225) · [libnsbmp.h:151](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L151)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f46fc262fa2a4665).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_collection_create](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L158)

- [`image\lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L72765)

  используйте это, чтобы снова очистить профиль после его заполнения

  **Форма вызова [`lodepng_clear_icc`](../../docs/core_catalog/bindings/image.lm2#L72765):**

  ```lm2
  image\lodepng\lodepng_clear_icc(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3326)

  Источник: [lodepng.h:789](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789) · [lodepng.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_d39ce62e93cd2cf2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_clear_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789)

- [`image\lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L72094)

  Вычислить CRC32 buffer

  **Форма вызова [`lodepng_crc32`](../../docs/core_catalog/bindings/image.lm2#L72094):**

  ```lm2
  image\lodepng\lodepng_crc32(input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2650)

  Источник: [lodepng.h:1111](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1111) · [lodepng.h:1112](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_4cc25f757019495a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_crc32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112)

- [`image\lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L72789)

  function инициализации, очистки и копирования для использования с этой структурой

  **Форма вызова [`lodepng_info_init`](../../docs/core_catalog/bindings/image.lm2#L72789):**

  ```lm2
  image\lodepng\lodepng_info_init(input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3357)

  Источник: [lodepng.h:772](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L772) · [lodepng.h:773](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ba40e23a73f71ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_info_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773)

- [`image\lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L72669)

  Прочтите заголовок PNG, но не сами данные. Это возвращает только ту информацию, которая находится в фрагменте IHDR PNG, например ширину, высоту и type цвета. Информация помещается в field info_png LodePNGState.

  **Форма вызова [`lodepng_inspect`](../../docs/core_catalog/bindings/image.lm2#L72669):**

  ```lm2
  image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:4403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-4403)

  Источник: [lodepng.h:988](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L988) · [lodepng.h:993](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_3b6e607ec23b22e4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_inspect](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993)

- [`image\lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L72214)

  заменяет, если существует

  **Форма вызова [`lodepng_set_icc`](../../docs/core_catalog/bindings/image.lm2#L72214):**

  ```lm2
  image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:3298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-3298)

  Источник: [lodepng.h:787](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L787) · [lodepng.h:788](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a2bd5d6cc416f4a3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_set_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788)

- [`image\lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L72805)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: zlib. Пример не запускался (NOT_RUN). Условия запуска: Имена входного и выходного файлов задаются аргументами.

  **Форма вызова [`lodepng_state_init`](../../docs/core_catalog/bindings/image.lm2#L72805):**

  ```lm2
  image\lodepng\lodepng_state_init(input_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C в исходном .cpp:** [lodepng.cpp:5644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-5644)

  Источник: [lodepng.h:971](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L971) · [lodepng.h:972](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_30e20f4112017807).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: lodepng: lodepng_state_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972)

- [`image\njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L73217)

  njGetHeight: Возвращает высоту (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetHeight() не определен.

  **Форма вызова [`njGetHeight`](../../docs/core_catalog/bindings/image.lm2#L73217):**

  ```lm2
  image\nanojpeg\njGetHeight()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanojpeg.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-912)

  Источник: [nanojpeg.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L144) · [nanojpeg.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L146)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_37f50cffca86a3bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njGetImage`](../../docs/core_catalog/bindings/image.lm2#L73250)

  njGetImage: возвращает декодированные данные изображения. Возвращает pointer на последнее изображение. Расположение memory побайтовое, сверху вниз, без каких-либо дополнений между строками. Пиксели цветных изображений будут храниться в виде трех последовательных byte для красного, зеленого и синего каналов. Таким образом, этот format данных совместим с format файлов PGM или PPM и texture format OpenGL GL_LUMINANCE8 или GL_RGB8. Если njDecode() завершился неудачно, результат njGetImage() не определен.

  **Форма вызова [`njGetImage`](../../docs/core_catalog/bindings/image.lm2#L73250):**

  ```lm2
  image\nanojpeg\njGetImage()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanojpeg.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-914)

  Источник: [nanojpeg.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L153) · [nanojpeg.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L160)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_837502caa5cd4d3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L73231)

  njGetWidth: Возвращает ширину (в пикселях) последнего декодированного изображения. Если njDecode() завершился неудачно, результат njGetWidth() не определен.

  **Форма вызова [`njGetWidth`](../../docs/core_catalog/bindings/image.lm2#L73231):**

  ```lm2
  image\nanojpeg\njGetWidth()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanojpeg.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-911)

  Источник: [nanojpeg.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L140) · [nanojpeg.c:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_ce856e10ad48ded1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\njInit`](../../docs/core_catalog/bindings/image.lm2#L73266)

  njInit: инициализировать NanoJPEG. По соображениям безопасности ее следует вызывать хотя бы один раз перед использованием любой другой function NanoJPEG.

  **Форма вызова [`njInit`](../../docs/core_catalog/bindings/image.lm2#L73266):**

  ```lm2
  image\nanojpeg\njInit()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [nanojpeg.c:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnanojpeg%2Fnanojpeg.c&lang=ru#line-869)

  Источник: [nanojpeg.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L127) · [nanojpeg.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nanojpeg/nanojpeg.c#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_nanojpeg.ru.md#method-capi_c0e83c8c0708b7a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: JPEG](https://ru.wikipedia.org/wiki/JPEG) · [Репозиторий: nanojpeg](https://svn.emphy.de/nanojpeg/!svn/bc/21/trunk/nanojpeg/)

- [`image\spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L67615)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_ctx_new`](../../docs/core_catalog/bindings/image.lm2#L67615):**

  ```lm2
  image\libspng\spng_ctx_new(input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4878)

  Источник: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_392bf2aedb4d1f23).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_new](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442)

- [`image\spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L68285)

  **Форма вызова [`spng_ctx_new2`](../../docs/core_catalog/bindings/image.lm2#L68285):**

  ```lm2
  image\libspng\spng_ctx_new2(input_alloc input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:4891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4891)

  Источник: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443) · [spng.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_88061e21f91406c0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_ctx_new2](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)

- [`image\spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67970)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_get_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67970):**

  ```lm2
  image\libspng\spng_get_ihdr(input_ctx input_ihdr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5373)

  Источник: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4a54a57ee691bae0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484)

- [`image\spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68209)

  **Форма вызова [`spng_get_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68209):**

  ```lm2
  image\libspng\spng_get_image_limits(input_ctx input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5150)

  Источник: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453) · [spng.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cec89e3e64ed8afe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)

- [`image\spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L67989)

  Официальные расширения

  **Форма вызова [`spng_get_offs`](../../docs/core_catalog/bindings/image.lm2#L67989):**

  ```lm2
  image\libspng\spng_get_offs(input_ctx input_offs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5586)

  Источник: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_4215e13185174e81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)

- [`image\spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L67715)

  **Форма вызова [`spng_get_option`](../../docs/core_catalog/bindings/image.lm2#L67715):**

  ```lm2
  image\libspng\spng_get_option(input_ctx input_option input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5285)

  Источник: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461) · [spng.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_628c2043a9864fdc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)

- [`image\spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L68026)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_get_plte`](../../docs/core_catalog/bindings/image.lm2#L68026):**

  ```lm2
  image\libspng\spng_get_plte(input_ctx input_plte)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5385)

  Источник: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_ea9cdf54a47dfa65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485)

- [`image\spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67822)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_get_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67822):**

  ```lm2
  image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5113)

  Источник: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_c452e85c0ac33785).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450)

- [`image\spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L68045)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_get_row_info`](../../docs/core_catalog/bindings/image.lm2#L68045):**

  ```lm2
  image\libspng\spng_get_row_info(input_ctx input_row_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:4009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4009)

  Источник: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e04feba715e4063b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_get_row_info](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)

- [`image\spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L67729)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_set_crc_action`](../../docs/core_catalog/bindings/image.lm2#L67729):**

  ```lm2
  image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5182)

  Источник: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_3dbde7db46bafc02).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_crc_action](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458)

- [`image\spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67976)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_set_ihdr`](../../docs/core_catalog/bindings/image.lm2#L67976):**

  ```lm2
  image\libspng\spng_set_ihdr(input_ctx input_ihdr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5604)

  Источник: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_f0c3d40e83d63d10).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507)

- [`image\spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68261)

  **Форма вызова [`spng_set_image_limits`](../../docs/core_catalog/bindings/image.lm2#L68261):**

  ```lm2
  image\libspng\spng_set_image_limits(input_ctx input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5138)

  Источник: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452) · [spng.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L452)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_cce390d3e476e845).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)

- [`image\spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L67996)

  Официальные расширения

  **Форма вызова [`spng_set_offs`](../../docs/core_catalog/bindings/image.lm2#L67996):**

  ```lm2
  image\libspng\spng_set_offs(input_ctx input_offs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:6011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6011)

  Источник: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_1faf385647f51d00).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)

- [`image\spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L67701)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_set_option`](../../docs/core_catalog/bindings/image.lm2#L67701):**

  ```lm2
  image\libspng\spng_set_option(input_ctx input_option input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5198)

  Источник: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_9f4f202d67e4017f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460)

- [`image\spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L68032)

  **Форма вызова [`spng_set_plte`](../../docs/core_catalog/bindings/image.lm2#L68032):**

  ```lm2
  image\libspng\spng_set_plte(input_ctx input_plte)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5621)

  Источник: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508) · [spng.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L508)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_67e9e850aeea4636).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)

- [`image\spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67629)

  **Форма вызова [`spng_set_png_buffer`](../../docs/core_catalog/bindings/image.lm2#L67629):**

  ```lm2
  image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5048)

  Источник: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446) · [spng.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L446)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_552c6bea3d2b8eb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)

- [`image\spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L67755)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: BSD-2-Clause. Пример не запускался (NOT_RUN). Условия запуска: PNG-файл пользователя.

  **Форма вызова [`spng_set_png_file`](../../docs/core_catalog/bindings/image.lm2#L67755):**

  ```lm2
  image\libspng\spng_set_png_file(input_ctx input_file)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5104)

  Источник: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_134d31867d5e71c0).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_file](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448)

- [`image\spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L67850)

  **Форма вызова [`spng_set_png_stream`](../../docs/core_catalog/bindings/image.lm2#L67850):**

  ```lm2
  image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [spng.c:5068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-5068)

  Источник: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447) · [spng.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L447)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e907cbd398cc104f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_set_png_stream](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)

- [`image\spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L68294)

  **Форма вызова [`spng_version_string`](../../docs/core_catalog/bindings/image.lm2#L68294):**

  ```lm2
  image\libspng\spng_version_string()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [spng.c:6137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-6137)

  Источник: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_d9df1417cdd8fcdb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: libspng: spng_version_string](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

- [`image\stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L78297)

  эта function возвращает ненулевое значение, если token анализируется, или 0, если он находится в EOF. Вывод: - lexer->token - это token ID, который является code point Unicode для одного token char, < 0 для многосимвольного или eof или ошибки - lexer->real_number — это константа double для CLEX_floatlit или CLEX_intlit, если STB_C_LEX_INTEGERS_AS_DOUBLES — lexer->int_number — integer константа для CLEX_intlit, если !STB_C_LEX_INTEGERS_AS_DOUBLES, или символ для CLEX_charlit - lexer->string — это string, завершающаяся 0, для CLEX_dqstring или CLEX_sqstring или CLEX_id — lexer->string_len — длина lexer->string в byte

  **Форма вызова [`stb_c_lexer_get_location`](../../docs/core_catalog/bindings/image.lm2#L78297):**

  ```lm2
  image\stb\stb_c_lexer_get_location(input_lexer input_where input_loc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_c_lexer.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-308)

  Источник: [stb_c_lexer.h:164](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L164) · [stb_c_lexer.h:172](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4b76c15cc15e2fe9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L79629)

  эта function инициализирует structure 'lexer'. Входные данные: - input_stream указывает на файл для анализа, загруженный в memory - input_stream_end указывает на конец файла или NULL, если вы используете 0-for-EOF - string_store  - storage, которое лексер может использовать для хранения проанализированных string. и идентификаторы — store_length — длина этого storage

  **Форма вызова [`stb_c_lexer_get_token`](../../docs/core_catalog/bindings/image.lm2#L79629):**

  ```lm2
  image\stb\stb_c_lexer_get_token(input_lexer)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_c_lexer.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-599)

  Источник: [stb_c_lexer.h:151](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L151) · [stb_c_lexer.h:163](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1afa0594bb19df85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L78332)

  function API

  **Форма вызова [`stb_c_lexer_init`](../../docs/core_catalog/bindings/image.lm2#L78332):**

  ```lm2
  image\stb\stb_c_lexer_init(input_lexer input_input_stream input_input_stream_end input_string_store input_store_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_c_lexer.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_c_lexer.h&lang=ru#line-298)

  Источник: [stb_c_lexer.h:297](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L297) · [stb_c_lexer.h:150](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_c_lexer.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_66dcdec71640afa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="example-capi_ce856e10ad48ded1"></a>
#### Пример: `image\njGetWidth`

Чтение ширины 16 после успешного декодирования baseline JPEG 16 × 8.

```lm2
Examples:
    usage:
        return: int
        run:
            return: image\njGetWidth()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_graphics_nanojpeg\Examples\usage\run()
```

Условия этого примера:

- The fixture runs njInit and successfully decodes a complete 16x8 baseline JPEG before calling this no-argument getter.
- Isolate the global decoder from concurrent decode/done calls and release its buffers with njDone.

Проверка ожидает нативный результат: `16`.

[Пример LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L43) · [Проверка LMX](../../docs/core_catalog/bindings/graphics_nanojpeg.help.lm2#L55)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-utilities-source"></a>
### Сборка текста из включаемых фрагментов

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `str`, `strs`, `count`, `filename` | Входной текст, массив фрагментов с их количеством или исходный файл. |
| `inject`, `path_to_includes`, `filename_for_line_directive` | Вставляемый текст, каталог включаемых файлов и имя исходника для директив строк. |
| `error` | Буфер сообщения об ошибке. |

- [`image\stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L77406)

  Загрузите файл 'filename' и выполните обработку включения string в нем. обратите внимание, что 'filename' открывается напрямую; 'path_to_includes' не используется. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_file`](../../docs/core_catalog/bindings/image.lm2#L77406):**

  ```lm2
  image\stb\stb_include_file(input_filename input_inject input_path_to_includes input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_include.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-361)

  Источник: [stb_include.h:76](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L76) · [stb_include.h:78](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L78)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_10bb9e9335d8c255).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L77425)

  Выполните обработку включения string 'str'. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_string`](../../docs/core_catalog/bindings/image.lm2#L77425):**

  ```lm2
  image\stb\stb_include_string(input_str input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_include.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-266)

  Источник: [stb_include.h:70](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L70) · [stb_include.h:71](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c5643ba4d958ca38).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L77650)

  Объедините string 'strs' и выполните обработку включения результата. Чтобы освободить return value, передайте его в stb_include_free().

  **Форма вызова [`stb_include_strings`](../../docs/core_catalog/bindings/image.lm2#L77650):**

  ```lm2
  image\stb\stb_include_strings(input_strs input_count input_inject input_path_to_includes input_filename_for_line_directive input_error)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_include.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_include.h&lang=ru#line-342)

  Источник: [stb_include.h:73](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L73) · [stb_include.h:74](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_include.h#L74)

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

- [`image\ico_find`](../../docs/core_catalog/bindings/image.lm2#L67208)

  Находит ближайший BMP в коллекции ICO.

  **Форма вызова [`ico_find`](../../docs/core_catalog/bindings/image.lm2#L67208):**

  ```lm2
  image\libnsbmp\ico_find(input_ico input_width input_height)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [libnsbmp.c:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=ru#line-1352)

  Источник: [libnsbmp.c:1351](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/src/libnsbmp.c#L1351) · [libnsbmp.h:222](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/netsurf_extra_libnsbmp.ru.md#method-capi_f7586062245cbde5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: BMP](https://ru.wikipedia.org/wiki/BMP) · [Репозиторий: libnsbmp: ico_find](https://github.com/netsurf-browser/libnsbmp/blob/3406e7e0bfb5a8edc73af1cd4ae39553907514fb/include/libnsbmp.h#L232)

- [`image\stbi_info`](../../docs/core_catalog/bindings/image.lm2#L77666)

  **Форма вызова [`stbi_info`](../../docs/core_catalog/bindings/image.lm2#L77666):**

  ```lm2
  image\stb\stbi_info(input_filename input_x input_y input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7449)

  Источник: [stb_image.h:564](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_924ba7fe92dcc409).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L564)

- [`image\stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L77187)

  **Форма вызова [`stbi_info2`](../../docs/core_catalog/bindings/image.lm2#L77187):**

  ```lm2
  image\stb\stbi_info2(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7470)

  Источник: [stb_image.h:553](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8ffb8d0cef572122).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L553)

- [`image\stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78519)

  **Форма вызова [`stbi_info2_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78519):**

  ```lm2
  image\stb\stbi_info2_from_callbacks(input_clbk input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7542)

  Источник: [stb_image.h:550](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ed6f87da2f145640).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L550)

- [`image\stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L79567)

  **Форма вызова [`stbi_info2_from_file`](../../docs/core_catalog/bindings/image.lm2#L79567):**

  ```lm2
  image\stb\stbi_info2_from_file(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7484)

  Источник: [stb_image.h:554](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0965de590fb48fb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L554)

- [`image\stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78624)

  **Форма вызова [`stbi_info2_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78624):**

  ```lm2
  image\stb\stbi_info2_from_memory(input_buffer input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7535)

  Источник: [stb_image.h:549](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549) · [stb_image.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L549)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_208e4a6c1cac3d19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info2_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L549)

- [`image\stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78537)

  **Форма вызова [`stbi_info_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78537):**

  ```lm2
  image\stb\stbi_info_from_callbacks(input_clbk input_user input_x input_y input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7525)

  Источник: [stb_image.h:559](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9c7079c3f82437d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L559)

- [`image\stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L77848)

  **Форма вызова [`stbi_info_from_file`](../../docs/core_catalog/bindings/image.lm2#L77848):**

  ```lm2
  image\stb\stbi_info_from_file(input_f input_x input_y input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7459)

  Источник: [stb_image.h:565](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_70315afc7cd80d80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L565)

- [`image\stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78643)

  получить размеры и компоненты изображения без полного декодирования (старый API)

  **Форма вызова [`stbi_info_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78643):**

  ```lm2
  image\stb\stbi_info_from_memory(input_buffer input_len input_x input_y input_comp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7518)

  Источник: [stb_image.h:557](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L557) · [stb_image.h:558](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_12797a4bed6a8c3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_info_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L558)

- [`image\stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L77173)

  **Форма вызова [`stbi_is_16_bit`](../../docs/core_catalog/bindings/image.lm2#L77173):**

  ```lm2
  image\stb\stbi_is_16_bit(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7495)

  Источник: [stb_image.h:566](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3889ece2565c1dea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L566)

- [`image\stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78502)

  **Форма вызова [`stbi_is_16_bit_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78502):**

  ```lm2
  image\stb\stbi_is_16_bit_from_callbacks(input_clbk input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7558)

  Источник: [stb_image.h:561](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d373e22fe50229ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L561)

- [`image\stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L79553)

  **Форма вызова [`stbi_is_16_bit_from_file`](../../docs/core_catalog/bindings/image.lm2#L79553):**

  ```lm2
  image\stb\stbi_is_16_bit_from_file(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7505)

  Источник: [stb_image.h:567](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6360e5466c592f45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L567)

- [`image\stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78607)

  **Форма вызова [`stbi_is_16_bit_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78607):**

  ```lm2
  image\stb\stbi_is_16_bit_from_memory(input_buffer input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:7549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-7549)

  Источник: [stb_image.h:560](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560) · [stb_image.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8bff1819179428f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_16_bit_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L560)

- [`image\stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L77178)

  **Форма вызова [`stbi_is_hdr`](../../docs/core_catalog/bindings/image.lm2#L77178):**

  ```lm2
  image\stb\stbi_is_hdr(input_filename)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1592)

  Источник: [stb_image.h:523](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5957a98128561320).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L523)

- [`image\stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78508)

  **Форма вызова [`stbi_is_hdr_from_callbacks`](../../docs/core_catalog/bindings/image.lm2#L78508):**

  ```lm2
  image\stb\stbi_is_hdr_from_callbacks(input_clbk input_user)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1619)

  Источник: [stb_image.h:520](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b9b91bed27dff0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr_from_callbacks](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L520)

- [`image\stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L79558)

  **Форма вызова [`stbi_is_hdr_from_file`](../../docs/core_catalog/bindings/image.lm2#L79558):**

  ```lm2
  image\stb\stbi_is_hdr_from_file(input_f)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1603)

  Источник: [stb_image.h:524](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_aab5484293591037).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr_from_file](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L524)

- [`image\stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78613)

  **Форма вызова [`stbi_is_hdr_from_memory`](../../docs/core_catalog/bindings/image.lm2#L78613):**

  ```lm2
  image\stb\stbi_is_hdr_from_memory(input_buffer input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_image.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image.h&lang=ru#line-1578)

  Источник: [stb_image.h:521](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521) · [stb_image.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_image.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b38869fa315f23e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb: stbi_is_hdr_from_memory](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_image.h#L521)

<a id="example-capi_f7586062245cbde5"></a>
#### Шаблон вызова: `image\ico_find`

Выбор точного размера 32 × 32 из разобранного ICO с изображениями 16 × 16 и 32 × 32.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\libnsbmp\ico_collection: ico
        uint16_t: width
        uint16_t: height
        return: @image\libnsbmp\bmp_image
        run:
            return: image\ico_find(ico width height)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `ico` | Live ico_collection initialized with valid bitmap callbacks and successfully analyzed with ico_analyse on a complete two-image 16x16/32x32 ICO fixture. |
| `width` | `32` — Requested icon width. |
| `height` | `32` — Requested icon height. |

Условия этого примера:

- The returned bmp_image is borrowed from the collection; keep the ICO bytes and collection live and finalize the collection afterwards.

Проверка ожидает нативный результат: `!= NULL`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Project the selected bmp_image.width through its admitted layout. | `32` |
| Project the selected bmp_image.height through its admitted layout. | `32` |

[Пример LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L63) · [Проверка LMX](../../docs/core_catalog/bindings/netsurf_extra_libnsbmp.help.lm2#L90)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-utilities-keys"></a>
### Ключи строк

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `n` | Число, из которого строится строка test_<n>. Результат лежит в общей памяти функции и заменяется следующим вызовом. |

- [`image\strkey`](../../docs/core_catalog/bindings/image.lm2#L77329)

  **Форма вызова [`strkey`](../../docs/core_catalog/bindings/image.lm2#L77329):**

  ```lm2
  image\stb\strkey(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [stb_ds.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_ds.h&lang=ru#line-1672)

  Источник: [stb_ds.h:1672](https://github.com/nothings/stb/blob/6b5799bae8a1fe3792691ef4b72ae26434c3e799/stb_ds.h#L1672) · [stb_ds.h:1672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stb/stb_ds.h#L1672)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_106a58ff7d7712fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
