# Кодирование и запись

Кодирование и запись — библиотеки cute_png, libspng, libwebp, LodePNG, QOI, SDL 3 и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L73773) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2236) | Работа с PNG и распаковка DEFLATE. |
| libspng | [Справка](../../docs/core_catalog/bindings/graphics_libspng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L64685) | Декодирование и кодирование PNG с явными контекстами и проверкой выходных размеров. |
| LodePNG | [Справка](../../docs/core_catalog/bindings/graphics_lodepng.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L68688) | Сжатие и распаковка PNG с явным выбором входного и выходного цветового режима. |
| QOI | [Справка](../../docs/core_catalog/bindings/graphics_qoi.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L70576) | Кодирование и декодирование Quite OK Image. |
| libwebp | [Справка](../../docs/core_catalog/bindings/media_libwebp.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L65727) | Кодирование и декодирование WebP, преобразование цвета и работа с анимацией. |
| SDL 3 | [Справка](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L71670) | Платформенные службы, ввод, звук, графика и переносимые операции стандартной библиотеки. |

<a id="purpose-encoding"></a>
## Кодирование и запись

Кодер получает пиксели с известными размерами и форматом и создаёт байты выбранного формата. Настройки качества, сжатия и фильтрации задавайте перед кодированием; результатом может быть файл, буфер или последовательность частей потока.

Например, строка из двух пикселей RGBA8 содержит восемь входных байтов. Кодеру передаются также ширина 2, высота 1 и соответствующий формат; длину сжатого результата сообщает операция кодирования.

<a id="family-encoding-settings"></a>
### Настройка кодера

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `config`, `enc_options`, `settings`, `picture`, `writer` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `rgb`, `rgba`, `bgr`, `bgra`, `rgbx`, `bgrx` | Входные пиксели изображения, строки или блока. RGB/BGR/RGBA задаёт порядок и число каналов; block-компрессоры stb принимают блок 4 × 4 пикселя. |
| `width`, `height` | Ширина и высота изображения в пикселях. |
| `rgb_stride`, `rgba_stride`, `bgr_stride`, `bgra_stride`, `rgbx_stride`, `bgrx_stride` | Шаг между началами строк пикселей в байтах. |
| `src`, `dst` | Исходное и целевое описание WebPPicture: Copy создаёт копию пикселей, View описывает область исходного изображения. |
| `left`, `top` | Левый верхний угол выбираемой области изображения. |
| `preset`, `quality`, `level` | Набор настроек, качество WebP от 0 до 100 и уровень lossless-предустановки от 0 до 9. |
| `arg1`, `arg2`, `arg3`, `arg4` | WebPConfigInitInternal: config, preset, quality, версия ABI. У WebPAnimEncoderOptionsInitInternal/WebPPictureInitInternal arg1 — описание для инициализации, arg2 — версия ABI. |

- [`image\WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L68063)

  Всегда следует вызывать для инициализации новой structure WebPAnimEncoderOptions перед изменением. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'enc_options', WebPAnimEncoderOptionsInit() должен завершиться успешно.

  **Форма вызова [`WebPAnimEncoderOptionsInit`](../../docs/core_catalog/bindings/image.lm2#L68063):**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInit(input_enc_options)
  ```

  **Реализация в заголовке:** [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:68054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68054)

  Источник: [mux.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:68054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68054) · [mux.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-462) · [Адаптер LMX: image.lm2:68054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68054)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_1f31a2390d092af0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66852)

  Внутренняя точка входа с проверкой версии.

  **Форма вызова [`WebPAnimEncoderOptionsInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66852):**

  ```lm2
  image\libwebp\WebPAnimEncoderOptionsInitInternal(input_arg1 input_arg2)
  ```

  **Реализация C:** [anim_encode.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-186)

  Источник: [mux.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:66843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66843) · [mux.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:66843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66843)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_a11af4e57cb8981c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L68103)

  Всегда следует вызывать для инициализации новой structure WebPConfig перед изменением. Возвращает false в случае несоответствия версий. WebPConfigInit() должен завершиться успешно, прежде чем использовать object 'config'. Обратите внимание, что значения по умолчанию — без потерь = 0 и качество = 75.

  **Форма вызова [`WebPConfigInit`](../../docs/core_catalog/bindings/image.lm2#L68103):**

  ```lm2
  image\libwebp\WebPConfigInit(input_config)
  ```

  **Реализация в заголовке:** [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:68095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68095)

  Источник: [encode.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-172) · [Адаптер LMX: image.lm2:68095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68095) · [encode.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:68095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68095)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_bcedf8aa6239e448).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66966)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPConfigInitInternal`](../../docs/core_catalog/bindings/image.lm2#L66966):**

  ```lm2
  image\libwebp\WebPConfigInitInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------ WebPConfig
  ------------------------------------------------------------------------------

  </details>

  **Реализация C:** [config_enc.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-27)

  Источник: [config_enc.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-23) · [encode.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-168) · [Адаптер LMX: image.lm2:66954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66954)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_6ff3241037a0669c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L66982)

  Активируйте режим сжатия без потерь с желаемым уровнем эффективности между 0 (самое быстрое, самое низкое сжатие) и 9 (медленное, лучшее сжатие). Хорошим уровнем по умолчанию является '6', обеспечивающий справедливый компромисс между скоростью сжатия и конечным размером сжатого файла. Эта function перезапишет несколько field из конфигурации: 'method', 'quality'  и 'lossless'. Возвращает false в случае ошибки parameter.

  **Форма вызова [`WebPConfigLosslessPreset`](../../docs/core_catalog/bindings/image.lm2#L66982):**

  ```lm2
  image\libwebp\WebPConfigLosslessPreset(input_config input_level)
  ```

  **Реализация C:** [config_enc.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-148)

  Источник: [encode.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:66971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66971) · [encode.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:66971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66971)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_282e1e9e6eda26bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L66949)

  Эта function инициализирует конфигурацию в соответствии с заранее определенным набором parameter (обозначаемых 'preset') и заданным коэффициентом качества. Эту function можно вызвать как замену WebPConfigInit(). Вернет false в случае ошибки.

  **Форма вызова [`WebPConfigPreset`](../../docs/core_catalog/bindings/image.lm2#L66949):**

  ```lm2
  image\libwebp\WebPConfigPreset(input_config input_preset input_quality)
  ```

  **Реализация в заголовке:** [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:66937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66937)

  Источник: [encode.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-181) · [Адаптер LMX: image.lm2:66937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66937) · [encode.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-185) · [Адаптер LMX: image.lm2:66937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66937)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3645636bbc685ea3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L68232)

  Перед любым использованием необходимо сначала вызвать следующее.

  **Форма вызова [`WebPMemoryWriterInit`](../../docs/core_catalog/bindings/image.lm2#L68232):**

  ```lm2
  image\libwebp\WebPMemoryWriterInit(input_writer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------
  WebPMemoryWriter: запись в memory.

  </details>

  **Реализация C:** [picture_enc.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-191)

  Источник: [picture_enc.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-188) · [encode.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-255) · [Адаптер LMX: image.lm2:68219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_d1f8d903f7ae051a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L68265)

  ------------------------------------------------------------------------------ Утилиты WebPPicture

  **Форма вызова [`WebPPictureAlloc`](../../docs/core_catalog/bindings/image.lm2#L68265):**

  ```lm2
  image\libwebp\WebPPictureAlloc(input_picture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Удобство распределения/освобождения на основе изображения->ширины/высоты:
  Выделите buffer y/u/v в соответствии со спецификацией цветового пространства/ширины/высоты.
  Примечание! Эта function при необходимости освободит предыдущий buffer.
  Возвращает false в случае ошибки memory.

  </details>

  **Реализация C:** [picture_enc.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-167)

  Источник: [encode.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-383) · [Адаптер LMX: image.lm2:68259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68259) · [encode.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-390) · [Адаптер LMX: image.lm2:68259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68259)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c6293a0054d472f3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L67856)

  Скопируйте пиксели из *src в *dst, используя WebPPictureAlloc. По возвращении *dst будет полностью владеть скопированными пикселями (это не представление). Изображение 'dst' не нужно инициализировать, поскольку его содержимое перезаписывается. Возвращает false в случае ошибки memory allocation.

  **Форма вызова [`WebPPictureCopy`](../../docs/core_catalog/bindings/image.lm2#L67856):**

  ```lm2
  image\libwebp\WebPPictureCopy(input_src input_dst)
  ```

  **Реализация C — варианты исходников:** [picture_rescale_enc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-63) · [picture_rescale_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-284)

  Источник: [encode.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-399) · [Адаптер LMX: image.lm2:67846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67846) · [encode.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:67846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67846)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b0af5fbd0891501e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L67346)

  самостоятельно обрезает изображение до прямоугольника, определяемого параметрами сверху/слева/ширины/высоты. Возвращает false в случае ошибки распределения memory или если прямоугольник находится за пределами исходного изображения. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'. Если исходное изображение использует цветовое пространство YUV420, верхняя и левая координаты будут привязаны к четным значениям.

  **Форма вызова [`WebPPictureCrop`](../../docs/core_catalog/bindings/image.lm2#L67346):**

  ```lm2
  image\libwebp\WebPPictureCrop(input_picture input_left input_top input_width input_height)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------ Обрезка изображения

  </details>

  **Реализация C — варианты исходников:** [picture_rescale_enc.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-132) · [picture_rescale_enc.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-290)

  Источник: [picture_rescale_enc.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-129) · [encode.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-429) · [Адаптер LMX: image.lm2:67332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67332)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_554798a652cb77cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L67228)

  Варианты вышеописанного, но с входом BGR(A|X).

  **Форма вызова [`WebPPictureImportBGR`](../../docs/core_catalog/bindings/image.lm2#L67228):**

  ```lm2
  image\libwebp\WebPPictureImportBGR(input_picture input_bgr input_bgr_stride)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Публичный API

  </details>

  **Реализация C:** [picture_csp_enc.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-804)

  Источник: [picture_csp_enc.c:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-800) · [encode.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:67218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67218)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_9b6600820a66fa70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L67241)

  **Форма вызова [`WebPPictureImportBGRA`](../../docs/core_catalog/bindings/image.lm2#L67241):**

  ```lm2
  image\libwebp\WebPPictureImportBGRA(input_picture input_bgra input_bgra_stride)
  ```

  **Реализация C:** [picture_csp_enc.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-811)

  Источник: [encode.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:67232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67232)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3fabaaadcf2b9009).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L67254)

  **Форма вызова [`WebPPictureImportBGRX`](../../docs/core_catalog/bindings/image.lm2#L67254):**

  ```lm2
  image\libwebp\WebPPictureImportBGRX(input_picture input_bgrx input_bgrx_stride)
  ```

  **Реализация C:** [picture_csp_enc.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-819)

  Источник: [encode.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:67245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67245)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0b4ffb27024b6476).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L67269)

  function преобразования цветового пространства для импорта образцов RGB. Предыдущий buffer будет освобожден, если таковой имеется. *buffer RGB должен иметь размер не менее высоты * rgb_stride. Возвращает false в случае ошибки memory.

  **Форма вызова [`WebPPictureImportRGB`](../../docs/core_catalog/bindings/image.lm2#L67269):**

  ```lm2
  image\libwebp\WebPPictureImportRGB(input_picture input_rgb input_rgb_stride)
  ```

  **Реализация C:** [picture_csp_enc.c:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-828)

  Источник: [encode.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-467) · [Адаптер LMX: image.lm2:67258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67258) · [encode.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:67258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67258)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_ef4ae24ae06a305d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L67283)

  То же, но для buffer RGBA.

  **Форма вызова [`WebPPictureImportRGBA`](../../docs/core_catalog/bindings/image.lm2#L67283):**

  ```lm2
  image\libwebp\WebPPictureImportRGBA(input_picture input_rgba input_rgba_stride)
  ```

  **Реализация C:** [picture_csp_enc.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-835)

  Источник: [encode.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-473) · [Адаптер LMX: image.lm2:67273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67273) · [encode.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:67273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67273)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_46fff7a4c70ddf21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L67298)

  То же, но для buffer RGBA. Импортирует RGB напрямую из input buffer битового format 32, игнорируя альфа-канал. Избегает необходимости копировать данные во временный 24-битовый buffer RGB для импорта только RGB.

  **Форма вызова [`WebPPictureImportRGBX`](../../docs/core_catalog/bindings/image.lm2#L67298):**

  ```lm2
  image\libwebp\WebPPictureImportRGBX(input_picture input_rgbx input_rgbx_stride)
  ```

  **Реализация C:** [picture_csp_enc.c:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-842)

  Источник: [encode.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-476) · [Адаптер LMX: image.lm2:67287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67287) · [encode.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:67287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67287)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_a920d631d26adc6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L68255)

  Всегда следует вызывать для инициализации structure. Возвращает false в случае несоответствия версий. Прежде чем использовать object 'picture', WebPPictureInit() должен завершиться успешно. Обратите внимание, что по умолчанию use_argb имеет значение false, а цветовое пространство — WEBP_YUV420.

  **Форма вызова [`WebPPictureInit`](../../docs/core_catalog/bindings/image.lm2#L68255):**

  ```lm2
  image\libwebp\WebPPictureInit(input_picture)
  ```

  **Реализация в заголовке:** [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:68247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68247)

  Источник: [encode.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:68247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68247) · [encode.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:68247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68247)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_363ed8a9161e8e96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L67311)

  Внутренняя, с проверкой версии, точка входа

  **Форма вызова [`WebPPictureInitInternal`](../../docs/core_catalog/bindings/image.lm2#L67311):**

  ```lm2
  image\libwebp\WebPPictureInitInternal(input_arg1 input_arg2)
  ```

  **Реализация C:** [picture_enc.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-37)

  Источник: [encode.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-372) · [Адаптер LMX: image.lm2:67303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67303) · [encode.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-373) · [Адаптер LMX: image.lm2:67303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67303)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e5338d740ac471af).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L67327)

  Измените масштаб изображения до нового размера по ширине x высоте. Если 'width' или 'height' (но не оба) равны 0, соответствующий размер будет рассчитан с сохранением соотношения сторон. Гамма-коррекция не применяется. Возвращает false в случае ошибки (неверный parameter или недостаточно memory).

  **Форма вызова [`WebPPictureRescale`](../../docs/core_catalog/bindings/image.lm2#L67327):**

  ```lm2
  image\libwebp\WebPPictureRescale(input_picture input_width input_height)
  ```

  **Реализация C — варианты исходников:** [picture_rescale_enc.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-209) · [picture_rescale_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-300)

  Источник: [encode.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-459) · [Адаптер LMX: image.lm2:67316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316) · [encode.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-464) · [Адаптер LMX: image.lm2:67316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67316)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_26c23d0e50a69b94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L67841)

  Извлекает вид из изображения 'src' в 'dst'. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'.

  **Форма вызова [`WebPPictureView`](../../docs/core_catalog/bindings/image.lm2#L67841):**

  ```lm2
  image\libwebp\WebPPictureView(input_src input_left input_top input_width input_height input_dst)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Извлекает вид из изображения 'src' в 'dst'. Прямоугольник представления определяется координатами пикселя верхнего левого угла (слева, сверху), а также его шириной и высотой. Этот прямоугольник должен полностью находиться внутри исходного изображения 'src'.

  Если исходное изображение использует цветовое пространство YUV420, верхняя и левая координаты будут привязаны к четным значениям. Изображение 'src' должно пережить изображение 'dst'. Допускается самоизвлечение изображения ('src' равно 'dst') как средство быстрого кадрирования (но учтите, что при этом исходный размер будет потерян).

  Изображение 'dst' не нужно инициализировать с помощью WebPPictureInit(), если оно отличается от 'src', поскольку его содержимое будет перезаписано. Возвращает false в случае недопустимых parameter.

  </details>

  **Реализация C:** [picture_rescale_enc.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-98)

  Источник: [encode.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:67825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67825) · [encode.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:67825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67825)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_21241bef99fb79c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L68341)

  Возвращает true, если 'config' не NULL и все parameter конфигурации находятся в допустимых диапазонах.

  **Форма вызова [`WebPValidateConfig`](../../docs/core_catalog/bindings/image.lm2#L68341):**

  ```lm2
  image\libwebp\WebPValidateConfig(input_config)
  ```

  <a id="worked-capi_c415a924a107d3a6"></a>
  **Пример на LMX · `WebPValidateConfig`**

  Соберём входные данные для `WebPValidateConfig` в одном описании метода.

  ```lm2
  ReadWebPValidateConfig:
      const: config :@image\libwebp\WebPConfig
      return: image\libwebp\WEBP_NODISCARD_int
      run:
          return: image\libwebp\WebPValidateConfig(config)
  ```

  При вызове `run` получим значение типа `WEBP_NODISCARD_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [config_enc.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fconfig_enc.c&lang=ru#line-100)

  Источник: [encode.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-201) · [Адаптер LMX: image.lm2:68335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68335) · [encode.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-203) · [Адаптер LMX: image.lm2:68335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68335)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c415a924a107d3a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69555)

  **Форма вызова [`lodepng_compress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69555):**

  ```lm2
  image\lodepng\lodepng_compress_settings_init(input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2319)

  Источник: [lodepng.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:69551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69551) · [lodepng.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:69551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69551)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_58558a2265a70e46).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:375 (lodepng: lodepng_compress_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-375) · [Адаптер LMX: image.lm2:69551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69551)

- [`image\lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69573)

  **Форма вызова [`lodepng_decompress_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69573):**

  ```lm2
  image\lodepng\lodepng_decompress_settings_init(input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2340)

  Источник: [lodepng.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:69569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69569) · [lodepng.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:69569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69569)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_a68ef3d835bd314a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:342 (lodepng: lodepng_decompress_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-342) · [Адаптер LMX: image.lm2:69569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69569)

- [`image\lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69582)

  **Форма вызова [`lodepng_encoder_settings_init`](../../docs/core_catalog/bindings/image.lm2#L69582):**

  ```lm2
  image\lodepng\lodepng_encoder_settings_init(input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:6905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6905)

  Источник: [lodepng.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-943) · [Адаптер LMX: image.lm2:69578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69578) · [lodepng.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-943) · [Адаптер LMX: image.lm2:69578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69578)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_088c0b6c09bb3563).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:943 (lodepng: lodepng_encoder_settings_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-943) · [Адаптер LMX: image.lm2:69578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69578)

<a id="family-encoding-frames"></a>
### Кодирование последовательности кадров

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `config`, `enc_options`, `enc` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `width`, `height` | Ширина и высота изображения в пикселях. |
| `frame`, `timestamp_ms` | Пиксели очередного кадра и время начала показа в миллисекундах. Заключительный Add с пустым указателем frame задаёт время окончания анимации. |
| `webp_data` | Выходное описание собранного массива байтов WebP. |
| `fourcc`, `chunk_data`, `copy_data` | Код части контейнера, её байты и выбор копирования. При copy_data = 0 исходная память остаётся доступной контейнеру. |
| `arg1`, `arg2`, `arg3`, `arg4` | У WebPAnimEncoderNewInternal: ширина, высота, настройки анимации и версия ABI. |

- [`image\WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L66932)

  Оптимизируйте данный frame для WebP, закодируйте его и добавьте в object WebPAnimEncoder. Последний вызов 'WebPAnimEncoderAdd' должен иметь значение Frame = NULL, что указывает на то, что больше фреймы добавляться не будут. Этот вызов также используется для определения продолжительности последнего frame. parameter: enc - (входной/выходной) object, к которому должен быть добавлен frame. frame - (входящие/исходящие) данные frame в format ARGB или YUV(A).

  **Результат:** В случае ошибки возвращается false, и frame->error_code устанавливается соответствующим образом.
  В противном случае возвращает true.

  **Форма вызова [`WebPAnimEncoderAdd`](../../docs/core_catalog/bindings/image.lm2#L66932):**

  ```lm2
  image\libwebp\WebPAnimEncoderAdd(input_enc input_frame input_timestamp_ms input_config)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Оптимизируйте данный frame для WebP, закодируйте его и добавьте в object WebPAnimEncoder. Последний вызов 'WebPAnimEncoderAdd' должен иметь значение Frame = NULL, что указывает на то, что больше фреймы добавляться не будут. Этот вызов также используется для определения продолжительности последнего frame. parameter: enc - (входной/выходной) object, к которому должен быть добавлен frame. frame - (входящие/исходящие) данные frame в format ARGB или YUV(A).

  Если он имеет format YUV(A), он будет преобразован в ARGB, что приведет к небольшой потере. timestamp_ms - (in) timestamp этого frame в миллисекундах. Продолжительность frame будет рассчитываться как "timestamp of next frame - timestamp of this frame". Следовательно, timestamp должны быть в неубывающем порядке. config — parameter кодировки (in); можно передать NULL, чтобы выбрать разумные значения по умолчанию.

  </details>

  **Реализация C:** [anim_encode.c:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1340)

  Источник: [mux.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:66914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66914) · [mux.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:66914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66914)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8ac153563341d092).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L66909)

  Соберите все добавленные frame в битовый поток WebP. Этому вызову должен предшествовать вызов 'WebPAnimEncoderAdd' с фреймом = NULL; в противном случае продолжительность последнего frame будет оценена внутренне. parameter: enc - (входной/выходной) object, из которого собираются frame. webp_data - (out)  сгенерировал битовый поток WebP.

  **Результат:** Правда об успехе.

  **Форма вызова [`WebPAnimEncoderAssemble`](../../docs/core_catalog/bindings/image.lm2#L66909):**

  ```lm2
  image\libwebp\WebPAnimEncoderAssemble(input_enc input_webp_data)
  ```

  **Реализация C:** [anim_encode.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1532)

  Источник: [mux.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-507) · [Адаптер LMX: image.lm2:66897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66897) · [mux.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:66897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66897)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_331ec3ec049d6de6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L68049)

  Удаляет object WebPAnimEncoder. parameter: enc - (входной/выходной) object, который необходимо удалить.

  **Форма вызова [`WebPAnimEncoderDelete`](../../docs/core_catalog/bindings/image.lm2#L68049):**

  ```lm2
  image\libwebp\WebPAnimEncoderDelete(input_enc)
  ```

  **Реализация C:** [anim_encode.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-321)

  Источник: [mux.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:68044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68044) · [mux.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:68044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68044)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_77e7f4934113d429).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L66870)

  Удаляет чанк с заданным 'fourcc' из object enc. parameter: enc - object (входной/выходной), из которого необходимо удалить чанк. fourcc - (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF", и т. д.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc или fourcc — это NULL.
  WEBP_MUX_NOT_FOUND - , если enc не содержит чанка с заданным fourcc.
  WEBP_MUX_OK - об успехе.

  **Форма вызова [`WebPAnimEncoderDeleteChunk`](../../docs/core_catalog/bindings/image.lm2#L66870):**

  ```lm2
  image\libwebp\WebPAnimEncoderDeleteChunk(input_enc input_fourcc)
  ```

  **Реализация C:** [anim_encode.c:1608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1608)

  Источник: [mux.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-573) · [Адаптер LMX: image.lm2:66857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66857) · [mux.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-582) · [Адаптер LMX: image.lm2:66857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66857)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_dc7c09c5d15e6571).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67441)

  Получает ссылку на данные чанка с идентификатором 'fourcc' в object enc. Вызывающая сторона не должна освобождать возвращенные данные. parameter: enc — object (in), из которого должны быть извлечены данные чанка; fourcc — (in) array символов, содержащий Fourcc чанка; например, "ICCP", "XMP ", "EXIF", и т. д. chunk_data - (out)  вернул данные фрагмента

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc, fourcc или chunk_data — это NULL.
  WEBP_MUX_NOT_FOUND - , если enc не содержит чанка с заданным идентификатором.
  WEBP_MUX_OK - об успехе.

  **Форма вызова [`WebPAnimEncoderGetChunk`](../../docs/core_catalog/bindings/image.lm2#L67441):**

  ```lm2
  image\libwebp\WebPAnimEncoderGetChunk(input_enc input_fourcc input_chunk_data)
  ```

  **Реализация C:** [anim_encode.c:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1602)

  Источник: [mux.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-559) · [Адаптер LMX: image.lm2:67425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67425) · [mux.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:67425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67425)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_47df5d34aefabc8f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L68040)

  Получите string ошибки, соответствующую самому последнему вызову, используя 'enc'. Возвращенная string принадлежит 'enc' и действительна только до следующего вызова WebPAnimEncoderAdd(), WebPAnimEncoderAssemble() или WebPAnimEncoderDelete(). parameter: enc - object (вход/выход), из которого должна быть получена string ошибки.

  **Результат:** NULL, если 'enc' равен NULL. В противном случае возвращается string ошибки, если при последнем вызове 'enc' произошла ошибка, или пустая string, если последний вызов был успешным.

  **Форма вызова [`WebPAnimEncoderGetError`](../../docs/core_catalog/bindings/image.lm2#L68040):**

  ```lm2
  image\libwebp\WebPAnimEncoderGetError(input_enc)
  ```

  <a id="worked-capi_32e7b163ed690ccb"></a>
  **Пример на LMX · `WebPAnimEncoderGetError`**

  Сохраним адрес, возвращённый `WebPAnimEncoderGetError`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char image\libwebp\WebPAnimEncoderGetError(enc)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [anim_encode.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1590)

  Источник: [mux.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:68030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68030) · [mux.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-527) · [Адаптер LMX: image.lm2:68030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68030)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_32e7b163ed690ccb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L66787)

  Создает и инициализирует object WebPAnimEncoder. parameter: ширина/высота - ширина холста (in) и высота анимации. enc_options - (in) parameter кодирования; можно передать NULL, чтобы выбрать разумные значения по умолчанию.

  **Результат:** pointer на вновь созданный object WebPAnimEncoder.
  Или NULL в случае ошибки memory.

  **Форма вызова [`WebPAnimEncoderNew`](../../docs/core_catalog/bindings/image.lm2#L66787):**

  ```lm2
  image\libwebp\WebPAnimEncoderNew(input_width input_height input_enc_options)
  ```

  **Реализация в заголовке:** [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:66775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66775)

  Источник: [mux.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:66775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66775) · [mux.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:66775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66775)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_eddeea7843a4610a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66804)

  Внутренняя точка входа с проверкой версии.

  **Форма вызова [`WebPAnimEncoderNewInternal`](../../docs/core_catalog/bindings/image.lm2#L66804):**

  ```lm2
  image\libwebp\WebPAnimEncoderNewInternal(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [anim_encode.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-240)

  Источник: [mux.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-467) · [Адаптер LMX: image.lm2:66792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66792) · [mux.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-468) · [Адаптер LMX: image.lm2:66792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66792)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_d730e3cbc79234f2).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L66892)

  ------------------------------------------------------------------------------ Фрагменты, не являющиеся изображениями.

  **Результат:** WEBP_MUX_INVALID_ARGUMENT — если enc, fourcc или chunk_data — это ошибка распределения memory NULL.
  WEBP_MUX_MEMORY_ERROR - on.
  WEBP_MUX_OK - об успехе.

  **Форма вызова [`WebPAnimEncoderSetChunk`](../../docs/core_catalog/bindings/image.lm2#L66892):**

  ```lm2
  image\libwebp\WebPAnimEncoderSetChunk(input_enc input_fourcc input_chunk_data input_copy_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Через API фрагментов следует управлять только фрагментами, не связанными с изображениями.
  (Часки, связанные с изображением: "ANMF", "VP8 ", "VP8L"  и "ALPH").

  Добавляет чанк с идентификатором 'fourcc' и данными 'chunk_data' в object enc.
  Любой существующий фрагмент(ы) с таким же идентификатором будет удален.
  parameter:
  enc - object (входной/выходной), к которому должен быть добавлен чанк fourcc - (in) array символов, содержащий fourcc данного чанка; например, "ICCP", "XMP ", "EXIF", и т. д.
  chunk_data - (in)  данные фрагмента, которые необходимо добавить.
  Значение copy_data - (in)  1 указывает, что данные WILL будут скопированы в object enc, а значение 0 указывает, что данные не будут скопированы. Если данные не копируются, они должны существовать до тех пор, пока не будет выполнен вызов WebPAnimEncoderAssemble().

  </details>

  **Реализация C:** [anim_encode.c:1595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fmux%2Fanim_encode.c&lang=ru#line-1595)

  Источник: [mux.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-534) · [Адаптер LMX: image.lm2:66875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66875) · [mux.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fmux.h&lang=ru#line-555) · [Адаптер LMX: image.lm2:66875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66875)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_19887ada13b0669f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

<a id="family-encoding-memory"></a>
### Кодирование в память

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `config`, `settings`, `state`, `ctx`, `picture`, `desc` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `image`, `img`, `data`, `rgb`, `rgba`, `bgr`, `bgra`, `row`, `scanline`, `src_r_one_byte_per_pixel`, `src_rg_two_byte_per_pixel`, `src_rgba_four_bytes_per_pixel` | Входные пиксели изображения, строки или блока. RGB/BGR/RGBA задаёт порядок и число каналов; block-компрессоры stb принимают блок 4 × 4 пикселя. |
| `width`, `height`, `w`, `h` | Ширина и высота изображения в пикселях. |
| `stride` | Шаг между началами строк пикселей в байтах. |
| `out`, `output`, `outsize`, `out_len` | Выходные адреса выделенного буфера и размера результата. WebPEncodeRGB* возвращает размер как результат метода; QOI записывает его в out_len. |
| `dest` | Выходной блок stb: 8 байтов для BC4/DXT1 и 16 байтов для BC5/DXT5. alpha выбирает DXT1 либо DXT5. |
| `in`, `insize` | Входные байты zlib и их длина при сжатии/распаковке. |
| `len`, `fmt`, `flags` | Размер входной памяти spng в байтах, формат пикселей и флаги кодирования. |
| `filename` | Имя файла для вариантов lodepng с окончанием _file. |
| `quality_factor`, `bitdepth`, `colortype`, `alpha`, `mode` | Качество WebP 0…100, тип/разрядность PNG или режим/наличие alpha для block-компрессора. |

- [`image\WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L67454)

  ------------------------------------------------------------------------------ Главный вызов

  **Форма вызова [`WebPEncode`](../../docs/core_catalog/bindings/image.lm2#L67454):**

  ```lm2
  image\libwebp\WebPEncode(input_config input_picture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Основной вызов кодирования после инициализации конфигурации и изображения. Размер 'picture' должен быть меньше 16384x16384 (см. WEBP_MAX_DIMENSION), а object 'config' должен быть допустимым.

  Возвращает false в случае ошибки, в противном случае — true. В случае ошибки картинка->error_code соответствующим образом обновляется.
  'picture' может хранить исходные сэмплы как на входе YUV(A), так и на входе ARGB, в зависимости от значения 'picture->use_argb'. Настоятельно рекомендуется использовать первое для кодирования с потерями, а второе — для кодирования без потерь (когда config.lossless имеет значение true).

  Обеспечивается автоматическое преобразование из одного format в другой, но оба они несут некоторые потери.

  </details>

  **Реализация C:** [webp_enc.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=ru#line-334)

  Источник: [encode.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-538) · [Адаптер LMX: image.lm2:67446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67446) · [encode.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-551) · [Адаптер LMX: image.lm2:67446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67446)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3a66edfca53c289c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L66257)

  **Форма вызова [`WebPEncodeBGR`](../../docs/core_catalog/bindings/image.lm2#L66257):**

  ```lm2
  image\libwebp\WebPEncodeBGR(input_bgr input_width input_height input_stride input_quality_factor input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-284) · [тело макроса: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

  Источник: [encode.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-54) · [Адаптер LMX: image.lm2:66244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66244)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_11353bcd24426031).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L66274)

  **Форма вызова [`WebPEncodeBGRA`](../../docs/core_catalog/bindings/image.lm2#L66274):**

  ```lm2
  image\libwebp\WebPEncodeBGRA(input_bgra input_width input_height input_stride input_quality_factor input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-285) · [тело макроса: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

  Источник: [encode.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-60) · [Адаптер LMX: image.lm2:66261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66261)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_21425cae84b9447b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L66326)

  **Форма вызова [`WebPEncodeLosslessBGR`](../../docs/core_catalog/bindings/image.lm2#L66326):**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGR(input_bgr input_width input_height input_stride input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-299) · [тело макроса: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

  Источник: [encode.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-74) · [Адаптер LMX: image.lm2:66315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66315)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_a034e6bffe8912dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L66341)

  **Форма вызова [`WebPEncodeLosslessBGRA`](../../docs/core_catalog/bindings/image.lm2#L66341):**

  ```lm2
  image\libwebp\WebPEncodeLosslessBGRA(input_bgra input_width input_height input_stride input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-300) · [тело макроса: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

  Источник: [encode.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-80) · [Адаптер LMX: image.lm2:66330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66330)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_e5a390aaaab8bf80).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L66359)

  Эти function эквивалентны вышеописанным, но сжимают без потерь. Файлы обычно больше format с потерями, но не страдают от потерь при сжатии. Обратите внимание, что эти function, как и версии с потерями, используют настройки библиотеки по умолчанию. Для режима без потерь это означает, что 'exact' отключен. Значения RGB в прозрачных областях будут изменены для улучшения сжатия. Чтобы избежать этого, используйте WebPEncode() и установите для WebPConfig::exact значение 1.

  **Форма вызова [`WebPEncodeLosslessRGB`](../../docs/core_catalog/bindings/image.lm2#L66359):**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGB(input_rgb input_width input_height input_stride input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-296) · [тело макроса: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

  Источник: [encode.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-64) · [Адаптер LMX: image.lm2:66345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66345) · [encode.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-71) · [Адаптер LMX: image.lm2:66345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66345)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_8f3f71e28ae90bc4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L66374)

  **Форма вызова [`WebPEncodeLosslessRGBA`](../../docs/core_catalog/bindings/image.lm2#L66374):**

  ```lm2
  image\libwebp\WebPEncodeLosslessRGBA(input_rgba input_width input_height input_stride input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-297) · [тело макроса: picture_enc.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-291)

  Источник: [encode.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-77) · [Адаптер LMX: image.lm2:66363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66363)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_9c0f880d78e94f4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

  <a id="scenario-more_systems_webp_lossless"></a>
  **Сохранить RGBA без потерь в WebP**

  Закодируем два RGBA-пикселя через WebPEncodeLosslessRGBA. Передадим шаг строки 8 байтов — расстояние от начала одной строки до следующей.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsWebpLossless:
      return: int
      run:
          pixels :[]uchar [20 40 60 255 90 120 150 128]
          encoded :@uchar 0
          size :size_t image\libwebp\WebPEncodeLosslessRGBA(@pixels[0] 2 1 8 @encoded)
          Standard\assert(size > 0 && encoded != 0)
          int:
              width := 0
              height := 0
          restored :@uchar image\libwebp\WebPDecodeRGBA(encoded size @width @height)
          Standard\assert(restored != 0 && width = 2 && height = 1)
          Standard\assert(Standard\memcmp(restored @pixels[0] 8) = 0)
          image\libwebp\WebPFree(restored)
          image\libwebp\WebPFree(encoded)
          Standard\puts("WebP lossless: 2 RGBA pixels preserved")
          return: 0
  ```

  Декодирование восстанавливает размеры 2 × 1 и все восемь байтов. Оба выделенных буфера освобождаются через WebPFree.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_webp_lossless.lm3&lang=ru&ref=main#line-1)

- [`image\WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L66293)

  ------------------------------------------------------------------------------ Звонок из одного окна! Без вопросов:

  **Форма вызова [`WebPEncodeRGB`](../../docs/core_catalog/bindings/image.lm2#L66293):**

  ```lm2
  image\libwebp\WebPEncodeRGB(input_rgb input_width input_height input_stride input_quality_factor input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает размер сжатых данных (на который указывает *output) или 0, если произошла ошибка. Сжатые данные должны быть освобождены вызывающей стороной с помощью вызова «WebPFree(*output)».
  Эти function сжимают с использованием format с потерями, а quality_factor может изменяться от 0 (меньший выходной файл, более низкое качество) до 100 (лучшее качество, больший выходной результат).

  </details>

  **Реализация через макрос:** [picture_enc.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-281) · [тело макроса: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

  Источник: [encode.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-42) · [Адаптер LMX: image.lm2:66278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66278) · [encode.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-51) · [Адаптер LMX: image.lm2:66278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66278)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_4e3a9aecffd47348).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L66310)

  **Форма вызова [`WebPEncodeRGBA`](../../docs/core_catalog/bindings/image.lm2#L66310):**

  ```lm2
  image\libwebp\WebPEncodeRGBA(input_rgba input_width input_height input_stride input_quality_factor input_output)
  ```

  **Реализация через макрос:** [picture_enc.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-282) · [тело макроса: picture_enc.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-275)

  Источник: [encode.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-57) · [Адаптер LMX: image.lm2:66297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66297)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_7a9b281277c1c9f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L67967)

  Возвращает номер версии кодировщика, упакованный в шестнадцатеричном формате с использованием 8 бит для каждой основной/вспомогательной/версии. Например: v2.5.7 — 0x020507.

  **Форма вызова [`WebPGetEncoderVersion`](../../docs/core_catalog/bindings/image.lm2#L67967):**

  ```lm2
  image\libwebp\WebPGetEncoderVersion()
  ```

  <a id="worked-capi_c90284965b3412c7"></a>
  **Пример на LMX · `WebPGetEncoderVersion`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  int:
      versionCode := image\libwebp\WebPGetEncoderVersion()
      sameVersion := versionCode = expectedVersion
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  **Реализация C:** [webp_enc.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fwebp_enc.c&lang=ru#line-36)

  Источник: [encode.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-38) · [Адаптер LMX: image.lm2:67941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67941) · [encode.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-40) · [Адаптер LMX: image.lm2:67941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67941)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_c90284965b3412c7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L69288)

  Эта function выделяет выходной buffer с помощью стандартного malloc и сохраняет размер в *outsize.

  **Фрагмент исходного примера:**

  ```c
  LodePNGState state;

  lodepng_state_init(&state);
  /*optionally customize the state*/

  error = lodepng_encode(&png, &pngsize, image, width, height, &state);
  if(!error) lodepng_save_file(png, pngsize, filename);

  /*if there's an error, display it*/
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  lodepng_state_cleanup(&state);
  free(png);
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_encode`](../../docs/core_catalog/bindings/image.lm2#L69288):**

  ```lm2
  image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:6510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6510)

  Источник: [lodepng.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1014) · [Адаптер LMX: image.lm2:69273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69273) · [lodepng.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1015) · [Адаптер LMX: image.lm2:69273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69273)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_ed4873d25120d1e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1015 (lodepng: lodepng_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1015) · [Адаптер LMX: image.lm2:69273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69273)

- [`image\lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L69233)

  То же, что lodepng_encode_memory, но всегда кодирует необработанное изображение 24-bit RGB.

  **Форма вызова [`lodepng_encode24`](../../docs/core_catalog/bindings/image.lm2#L69233):**

  ```lm2
  image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:6881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6881)

  Источник: [lodepng.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:69220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69220) · [lodepng.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:69220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69220)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_0c064af48e4e2820).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:217 (lodepng: lodepng_encode24)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:69220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69220)

- [`image\lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L68877)

  То же, что lodepng_encode_file, но всегда кодирует необработанное изображение 24-bit RGB.

  **Форма вызова [`lodepng_encode24_file`](../../docs/core_catalog/bindings/image.lm2#L68877):**

  ```lm2
  image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6900)

  Источник: [lodepng.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-240) · [Адаптер LMX: image.lm2:68866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68866) · [lodepng.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:68866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68866)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_408cd4b16bc67690).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:244 (lodepng: lodepng_encode24_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-244) · [Адаптер LMX: image.lm2:68866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68866)

- [`image\lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L69243)

  То же, что lodepng_encode_memory, но всегда кодирует необработанное изображение 32-bit RGBA.

  **Фрагмент исходного примера:**

  ```c
  */
  void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    unsigned char* png;
    size_t pngsize;

    unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
    if(!error) lodepng_save_file(png, pngsize, filename);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    free(png);
  }
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_encode32`](../../docs/core_catalog/bindings/image.lm2#L69243):**

  ```lm2
  image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6877)

  Источник: [lodepng.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-212) · [Адаптер LMX: image.lm2:69220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69220) · [lodepng.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:69220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69220)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_15df76dd4fba9072).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:213 (lodepng: lodepng_encode32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-213) · [Адаптер LMX: image.lm2:69220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69220)

  <a id="scenario-png-rgba-roundtrip"></a>
  **Сохранить цвет и прозрачность в PNG**

  Создадим изображение 2×2 из четырёх RGBA-пикселей: у каждого по три цветовых канала и канал прозрачности. Сохраним PNG в память и прочитаем его обратно.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/image.lm2"

  PngRgbaRoundtrip:
      return: int
      run:
          pixels :[]uchar [255 0 0 255 0 255 0 255 0 0 255 128 255 255 255 255]
          @uchar:
              png := 0
              restored := 0
          size :size_t 0
          uint:
              width := 0
              height := 0
              error := image\lodepng_encode32(@png @size @pixels[0] 2 2)
          if: error != 0
              Standard\free(png)
              return: 1
          error := image\lodepng_decode32(@restored @width @height png size)
          Standard\free(png)
          if: error != 0
              Standard\free(restored)
              return: 1
          ok :int (width = 2 && height = 2 && Standard\memcmp(restored @pixels[0] 16) = 0)
          Standard\free(restored)
          if: ok = 0
              return: 1
          Standard\puts("png-rgba-roundtrip: ok")
          return: 0
  ```

  Восстанавливаются размеры 2×2 и все 16 байтов, включая полупрозрачный пиксель. Оба буфера, выделенные LodePNG, освобождаются.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.lm3&lang=ru&ref=main#line-1)

- [`image\lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L68886)

  То же, что lodepng_encode_file, но всегда кодирует необработанное изображение 32-bit RGBA.

  **Фрагмент исходного примера:**

  ```c
  Encode from raw pixels to disk with a single function call
  The image argument has width * height RGBA pixels or width * height * 4 bytes
  */
  void encodeOneStep(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    /*Encode the image*/
    unsigned error = lodepng_encode32_file(filename, image, width, height);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));
  }

  /*
  Example 2
  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_encode32_file`](../../docs/core_catalog/bindings/image.lm2#L68886):**

  ```lm2
  image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:6896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6896)

  Источник: [lodepng.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-233) · [Адаптер LMX: image.lm2:68866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68866) · [lodepng.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-237) · [Адаптер LMX: image.lm2:68866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68866)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_83cc33ae18519da7).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:237 (lodepng: lodepng_encode32_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-237) · [Адаптер LMX: image.lm2:68866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68866)

- [`image\lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L68907)

  Преобразует необработанные данные пикселей в файл PNG на диске. То же, что и другие function кодирования, но вместо этого в качестве вывода принимает имя файла.

  **Форма вызова [`lodepng_encode_file`](../../docs/core_catalog/bindings/image.lm2#L68907):**

  ```lm2
  image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При этом существующие файлы перезаписываются без предупреждения!

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

  </details>

  **Реализация C в исходном .cpp:** [lodepng.cpp:6886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6886)

  Источник: [lodepng.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-221) · [Адаптер LMX: image.lm2:68891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68891) · [lodepng.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:68891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68891)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_da57b44af1e26f1d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:229 (lodepng: lodepng_encode_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-229) · [Адаптер LMX: image.lm2:68891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68891)

- [`image\lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L69268)

  Преобразует необработанные данные пикселей в изображение PNG в memory. Тип цвета и разрядность выходного изображения PNG выбрать нельзя, они автоматически определяются типом цвета, разрядностью и содержанием входных пиксельных данных. Примечание. Для 16-bit на цвет канала необходим format с прямым порядком byte, как это делает PNG. Должен быть освобожден после использования с free(*out). w * h * (byte на пиксель), количество byte на пиксель зависит от типа цвета и битовой глубины.

  **Результат:** error code LodePNG (0 означает отсутствие ошибки).

  **Форма вызова [`lodepng_encode_memory`](../../docs/core_catalog/bindings/image.lm2#L69268):**

  ```lm2
  image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:6863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-6863)

  Источник: [lodepng.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-192) · [Адаптер LMX: image.lm2:69248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248) · [lodepng.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:69248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_91bd9cc5e98c4bfb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:208 (lodepng: lodepng_encode_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-208) · [Адаптер LMX: image.lm2:69248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69248)

  <a id="scenario-png-gray-to-rgba"></a>
  **Прочитать серый PNG как RGBA**

  Сохраним четыре уровня серого: 0, 85, 170 и 255. Сначала прочитаем только размеры PNG из заголовка, затем запросим полное изображение RGBA.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/image.lm2"
  include: "../bindings/extensions/lodepng.lm2"

  PngGrayToRgba:
      return: int
      run:
          gray :[]uchar [0 85 170 255]
          @uchar:
              png := 0
              rgba := 0
          size :size_t 0
          uint:
              width := 0
              height := 0
              error := image\lodepng_encode_memory(@png @size @gray[0] 4 1 LodepngNative\LCT_GREY() 8)
          if: error != 0
              Standard\free(png)
              return: 1
          state :image\lodepng\LodePNGState
          image\lodepng_state_init(@state)
          error := image\lodepng_inspect(@width @height @state png size)
          image\lodepng_state_cleanup(@state)
          if: error != 0 || width != 4 || height != 1
              Standard\free(png)
              return: 1
          error := image\lodepng_decode32(@rgba @width @height png size)
          Standard\free(png)
          if: error != 0
              Standard\free(rgba)
              return: 1
          ok :int (width = 4 && height = 1)
          i :uint 0
          while: i < 4
              if: rgba[4 * i] != gray[i] || rgba[4 * i + 1] != gray[i] || rgba[4 * i + 2] != gray[i] || rgba[4 * i + 3] != 255
                  ok := 0
              i += 1
          Standard\free(rgba)
          if: ok = 0
              return: 1
          Standard\puts("png-gray-to-rgba: ok")
          return: 0
  ```

  Размер равен 4×1. Каждый серый уровень повторяется в красном, зелёном и синем каналах; добавленный альфа-канал равен 255.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.lm3&lang=ru&ref=main#line-1)

- [`image\lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L69182)

  Сжимает данные с помощью Zlib. Перераспределяет выходной buffer и добавляет данные. Zlib добавляет небольшой заголовок и трейлер вокруг данных выкачивания. Данные выводятся в format спецификации zlib. Либо *out должен быть NULL, а *outsize должен быть 0, либо *out должен быть допустимым buffer и *outsize его размера в byte. out должен быть освобожден пользователем после использования.

  **Форма вызова [`lodepng_zlib_compress`](../../docs/core_catalog/bindings/image.lm2#L69182):**

  ```lm2
  image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2241)

  Источник: [lodepng.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1141) · [Адаптер LMX: image.lm2:69156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69156) · [lodepng.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1148) · [Адаптер LMX: image.lm2:69156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69156)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_1deed667362136f4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1148 (lodepng: lodepng_zlib_compress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1148) · [Адаптер LMX: image.lm2:69156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69156)

- [`image\lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L69215)

  Распаковывает данные Zlib. Перераспределяет выходной buffer и добавляет данные. Данные должны соответствовать спецификации zlib. Либо *out должен быть NULL, а *outsize должен быть 0, либо *out должен быть допустимым buffer и *outsize его размера в byte. out должен быть освобожден пользователем после использования.

  **Форма вызова [`lodepng_zlib_decompress`](../../docs/core_catalog/bindings/image.lm2#L69215):**

  ```lm2
  image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2202)

  Источник: [lodepng.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1129) · [Адаптер LMX: image.lm2:69187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69187) · [lodepng.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:69187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69187)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_f23d619238289cc6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1135 (lodepng: lodepng_zlib_decompress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:69187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69187)

- [`image\qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L70639)

  Закодируйте необработанные пиксели RGB или RGBA в изображение QOI в memory.

  **Форма вызова [`qoi_encode`](../../docs/core_catalog/bindings/image.lm2#L70639):**

  ```lm2
  image\qoi\qoi_encode(input_data input_desc input_out_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function либо возвращает NULL в случае сбоя (неверные parameter или сбой malloc), либо pointer на закодированные данные в случае успеха. В случае успеха out_len устанавливается на размер закодированных данных в byte.

  После использования возвращаемые данные qoi должны иметь вид free()d.

  </details>

  **Реализация в заголовке:** [qoi.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-356) · [Адаптер LMX: image.lm2:70629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70629)

  Источник: [qoi.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-270) · [Адаптер LMX: image.lm2:70629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70629) · [qoi.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-278) · [Адаптер LMX: image.lm2:70629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70629)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_de18374fa8b80584).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QOI (image format) (англ.)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: qoi.h:278 (qoi: qoi_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-278) · [Адаптер LMX: image.lm2:70629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70629)

  <a id="scenario-more_systems_qoi_pixels"></a>
  **Сохранить прозрачные пиксели в QOI**

  Закодируем три пикселя RGBA в памяти. RGBA хранит красный, зелёный, синий каналы и прозрачность отдельными байтами.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/graphics_qoi.lm2"

  MoreSystemsQoiPixels:
      return: int
      run:
          pixels :[]uchar [255 0 0 255 0 255 0 128 0 0 255 0]
          image\qoi\qoi_desc: format restored
          format\width := 3
          format\height := 1
          format\channels := 4
          format\colorspace := QoiNative\QOI_SRGB()
          size :int 0
          encoded :@ image\qoi\qoi_encode(@pixels[0] @format @size)
          Standard\assert(encoded != 0 && size > 0)
          decoded :@ image\qoi\qoi_decode(encoded size @restored 4)
          Standard\assert(decoded != 0 && restored\width = 3 && restored\height = 1 && restored\channels = 4)
          Standard\assert(Standard\memcmp(decoded @pixels[0] 12) = 0)
          Standard\free(decoded)
          Standard\free(encoded)
          Standard\puts("QOI: 3 RGBA pixels preserved")
          return: 0
  ```

  После декодирования размеры, число каналов и все 12 байтов совпадают. Освободим оба выделенных библиотекой буфера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_qoi_pixels.lm3&lang=ru&ref=main#line-1)

- [`image\spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L65393)

  **Форма вызова [`spng_encode_chunks`](../../docs/core_catalog/bindings/image.lm2#L65393):**

  ```lm2
  image\libspng\spng_encode_chunks(input_ctx)
  ```

  **Реализация C:** [spng.c:4703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4703)

  Источник: [spng.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:65383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65383)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_e8f0e78507f64cd6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:482 (libspng: spng_encode_chunks)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-482) · [Адаптер LMX: image.lm2:65383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-65383)

- [`image\spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L64762)

  Кодировать

  **Фрагмент исходного примера:**

  ```c
  /* When encoding fmt is the source format */
  /* SPNG_FMT_PNG is a special value that matches the format in ihdr */
  fmt = SPNG_FMT_PNG;

  /* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
  ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

  if(ret)
  {
      printf("spng_encode_image() error: %s\n", spng_strerror(ret));
      goto encode_error;
  }

  ```

  Передайте изображение PNG. Лицензия примера — BSD-2-Clause.

  **Форма вызова [`spng_encode_image`](../../docs/core_catalog/bindings/image.lm2#L64762):**

  ```lm2
  image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
  ```

  **Реализация C:** [spng.c:4737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4737)

  Источник: [spng.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-476) · [Адаптер LMX: image.lm2:64749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64749) · [spng.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:64749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64749)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_07743c075eb49b7e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:477 (libspng: spng_encode_image)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:64749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64749)

- [`image\spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L64730)

  **Форма вызова [`spng_encode_row`](../../docs/core_catalog/bindings/image.lm2#L64730):**

  ```lm2
  image\libspng\spng_encode_row(input_ctx input_row input_len)
  ```

  **Реализация C:** [spng.c:4694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4694)

  Источник: [spng.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:64721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64721) · [spng.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:64721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64721)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_05ef9982c7700f1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:481 (libspng: spng_encode_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:64721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64721)

- [`image\spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L64744)

  Прогрессивное кодирование

  **Форма вызова [`spng_encode_scanline`](../../docs/core_catalog/bindings/image.lm2#L64744):**

  ```lm2
  image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
  ```

  **Реализация C:** [spng.c:4685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=ru#line-4685)

  Источник: [spng.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-479) · [Адаптер LMX: image.lm2:64734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64734) · [spng.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:64734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64734)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_libspng.ru.md#method-capi_200cb244074c7024).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: spng.h:480 (libspng: spng_encode_scanline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:64734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-64734)

- [`image\stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L75941)

  **Форма вызова [`stb_compress_bc4_block`](../../docs/core_catalog/bindings/image.lm2#L75941):**

  ```lm2
  image\stb\stb_compress_bc4_block(input_dest input_src_r_one_byte_per_pixel)
  ```

  **Реализация в заголовке:** [stb_dxt.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-619) · [Адаптер LMX: image.lm2:75933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75933)

  Источник: [stb_dxt.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-60) · [Адаптер LMX: image.lm2:75933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75933) · [stb_dxt.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-60) · [Адаптер LMX: image.lm2:75933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75933)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_53676c15ead4d085).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L75953)

  **Форма вызова [`stb_compress_bc5_block`](../../docs/core_catalog/bindings/image.lm2#L75953):**

  ```lm2
  image\stb\stb_compress_bc5_block(input_dest input_src_rg_two_byte_per_pixel)
  ```

  **Реализация в заголовке:** [stb_dxt.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-624) · [Адаптер LMX: image.lm2:75945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75945)

  Источник: [stb_dxt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-61) · [Адаптер LMX: image.lm2:75945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75945) · [stb_dxt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-61) · [Адаптер LMX: image.lm2:75945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75945)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8e54211c2571b933).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L75969)

  **Форма вызова [`stb_compress_dxt_block`](../../docs/core_catalog/bindings/image.lm2#L75969):**

  ```lm2
  image\stb\stb_compress_dxt_block(input_dest input_src_rgba_four_bytes_per_pixel input_alpha input_mode)
  ```

  **Реализация в заголовке:** [stb_dxt.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-601) · [Адаптер LMX: image.lm2:75958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75958)

  Источник: [stb_dxt.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-59) · [Адаптер LMX: image.lm2:75958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75958) · [stb_dxt.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_dxt.h&lang=ru#line-59) · [Адаптер LMX: image.lm2:75958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75958)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a195492b4a42878c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-encoding-output"></a>
### Запись в файл или поток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `data` | В stbi_write*/qoi_write — входные пиксели; в WebPMemoryWrite — уже закодированная порция байтов, добавляемая в writer. |
| `picture`, `writer` | WebPPicture, чьё поле custom_ptr указывает на WebPMemoryWriter; writer хранит накапливаемые байты и освобождается через Clear. |
| `surface` | Поверхность SDL, которую сохраняют целиком либо изменяют через WriteSurfacePixel. |
| `desc` | Настройки кодера, состояние PNG/WebP, изображение и накопитель результата. Перед заполнением полей вызовите соответствующий Init. |
| `img` | Входные пиксели изображения, строки или блока. RGB/BGR/RGBA задаёт порядок и число каналов; block-компрессоры stb принимают блок 4 × 4 пикселя. |
| `w`, `h` | Ширина и высота изображения в пикселях. |
| `stride_in_bytes` | Шаг между началами строк пикселей в байтах. |
| `file`, `file_name`, `filename`, `dst`, `func`, `context`, `closeio` | Выходной файл/поток или callback записи с данными context. closeio задаёт закрытие потока после записи. |
| `buffer`, `buffersize`, `data_size` | Готовые байты файла и их длина для lodepng_save_file; у WebPMemoryWrite data_size — длина порции, накапливаемой writer. |
| `x`, `y`, `r`, `g`, `b`, `a` | В SDL_WriteSurfacePixel x/y — координаты, r/g/b/a — записываемый цвет. В stbi_write_jpg x/y — размеры изображения. |
| `comp`, `quality`, `flip_boolean` | Число каналов, качество JPEG и включение вертикального отражения перед записью. |
| `out_path_image`, `out_path_atlas_txt`, `atlas`, `imgs`, `img_count`, `names` | Файлы изображения/описания атласа, пиксели атласа и массив описаний спрайтов с их количеством и именами. |

- [`image\SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L72300)

  Сохраните поверхность в файл format BMP.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveBMP`](../../docs/core_catalog/bindings/image.lm2#L72300):**

  ```lm2
  image\sdl\SaveBMP(input_surface input_file)
  ```

  <a id="worked-capi_f79eab64b1311f46"></a>
  **Пример на LMX · `SDL_SaveBMP`**

  Сохраним ответ `SaveBMP` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool image\sdl\SaveBMP(surface file)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поверхности с bit 24, bit 32 и битовым format 8 с палитрой сохраняются непосредственно в BMP. Другие format RGB с bit 8 или выше преобразуются в поверхность bit 24 или, если они имеют альфа-mask или цветовой ключ, в поверхность bit 32 перед сохранением. format YUV и палитры 1-bit и 4-bit не поддерживаются.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadBMP
  са: SDL_SaveBMP_IO

  </details>

  **Реализация C:** [SDL_bmp.c:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=ru#line-930)

  Источник: [SDL_surface.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-620) · [Адаптер LMX: image.lm2:72291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72291) · [SDL_surface.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-642) · [Адаптер LMX: image.lm2:72291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_f79eab64b1311f46).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SaveBMP](https://wiki.libsdl.org/SDL3/SDL_SaveBMP) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L72514)

  Сохраните поверхность в доступном для поиска stream данных SDL в format BMP.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SaveBMP_IO`](../../docs/core_catalog/bindings/image.lm2#L72514):**

  ```lm2
  image\sdl\SaveBMP_IO(input_surface input_dst input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поверхности с bit 24, bit 32 и битовым format 8 с палитрой сохраняются непосредственно в BMP. Другие format RGB с bit 8 или выше преобразуются в поверхность bit 24 или, если они имеют альфа-mask или цветовой ключ, в поверхность bit 32 перед сохранением. format YUV и палитры 1-bit и 4-bit не поддерживаются.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  sa: SDL_LoadBMP_IO
  са: SDL_SaveBMP

  </details>

  **Реализация C:** [SDL_bmp.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_bmp.c&lang=ru#line-913)

  Источник: [SDL_surface.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-594) · [Адаптер LMX: image.lm2:72503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72503) · [SDL_surface.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-618) · [Адаптер LMX: image.lm2:72503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72503)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_7afedbc6933c8b51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SaveBMP_IO](https://wiki.libsdl.org/SDL3/SDL_SaveBMP_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SavePNG`](../../docs/core_catalog/bindings/image.lm2#L72308)

  Сохраните поверхность в файл format PNG.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SavePNG`](../../docs/core_catalog/bindings/image.lm2#L72308):**

  ```lm2
  image\sdl\SavePNG(input_surface input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_LoadPNG
  са: SDL_SavePNG_IO

  </details>

  **Реализация C:** [SDL_stb.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=ru#line-513)

  Источник: [SDL_surface.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-714) · [Адаптер LMX: image.lm2:72291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72291) · [SDL_surface.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-730) · [Адаптер LMX: image.lm2:72291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72291)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_a6b72834e54a8247).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SavePNG](https://wiki.libsdl.org/SDL3/SDL_SavePNG) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L72523)

  Сохраните поверхность в доступном для поиска stream данных SDL в format PNG.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_SavePNG_IO`](../../docs/core_catalog/bindings/image.lm2#L72523):**

  ```lm2
  image\sdl\SavePNG_IO(input_surface input_dst input_closeio)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  с: Эта function доступна с SDL 3.4.0.

  sa: SDL_LoadPNG_IO
  са: SDL_SavePNG

  </details>

  **Реализация C:** [SDL_stb.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_stb.c&lang=ru#line-426)

  Источник: [SDL_surface.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-694) · [Адаптер LMX: image.lm2:72503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72503) · [SDL_surface.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:72503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72503)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_e4fbf337035cd760).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_SavePNG_IO](https://wiki.libsdl.org/SDL3/SDL_SavePNG_IO) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L72376)

  Записывает один пиксель на поверхность.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WriteSurfacePixel`](../../docs/core_catalog/bindings/image.lm2#L72376):**

  ```lm2
  image\sdl\WriteSurfacePixel(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ставит правильность выше скорости: она подходит для модульных тестов, но не предназначена для использования в игровом движке.

  Как и SDL_MapRGBA, здесь используется весь диапазон 0..255  при преобразовании компонентов цвета из format пикселей с количеством bit менее 8 на компонент RGB.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:2947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-2947)

  Источник: [SDL_surface.h:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1714) · [Адаптер LMX: image.lm2:72361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72361) · [SDL_surface.h:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1738) · [Адаптер LMX: image.lm2:72361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_42b1c98d7e3dedd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteSurfacePixel](https://wiki.libsdl.org/SDL3/SDL_WriteSurfacePixel) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L72396)

  Записывает один пиксель на поверхность.

  **Результат:** true при успехе или false при ошибке; подробности ошибки можно получить вызовом SDL_GetError().

  **Форма вызова [`SDL_WriteSurfacePixelFloat`](../../docs/core_catalog/bindings/image.lm2#L72396):**

  ```lm2
  image\sdl\WriteSurfacePixelFloat(input_surface input_x input_y input_r input_g input_b input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function ставит правильность выше скорости: она подходит для модульных тестов, но не предназначена для использования в игровом движке.

  потокобезопасность: эту function можно вызывать в разных thread с разными поверхностями.

  Функция доступна с версии SDL 3.2.0.

  </details>

  **Реализация C:** [SDL_surface.c:3003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fvideo%2FSDL_surface.c&lang=ru#line-3003)

  Источник: [SDL_surface.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1740) · [Адаптер LMX: image.lm2:72381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72381) · [SDL_surface.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_surface.h&lang=ru#line-1761) · [Адаптер LMX: image.lm2:72381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72381)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md#method-capi_81995cd50ea221f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Simple DirectMedia Layer](https://ru.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Документация: SDL_WriteSurfacePixelFloat](https://wiki.libsdl.org/SDL3/SDL_WriteSurfacePixelFloat) · [Репозиторий: sdl3](https://github.com/libsdl-org/SDL)

- [`image\WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L66491)

  Пользовательский модуль записи, который будет использоваться с WebPMemoryWriter, как custom_ptr. По завершении write.mem и write.size будут хранить закодированные данные. write.mem необходимо освободить, вызвав WebPMemoryWriterClear.

  **Форма вызова [`WebPMemoryWrite`](../../docs/core_catalog/bindings/image.lm2#L66491):**

  ```lm2
  image\libwebp\WebPMemoryWrite(input_data input_data_size input_picture)
  ```

  **Реализация C:** [picture_enc.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-197)

  Источник: [encode.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-261) · [Адаптер LMX: image.lm2:66480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66480) · [encode.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-264) · [Адаптер LMX: image.lm2:66480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66480)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_338aa5b20e2e9a84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L68225)

  Для освобождения memory write->mem необходимо вызвать следующую команду. Сам object 'writer' не освобождается.

  **Форма вызова [`WebPMemoryWriterClear`](../../docs/core_catalog/bindings/image.lm2#L68225):**

  ```lm2
  image\libwebp\WebPMemoryWriterClear(input_writer)
  ```

  **Реализация C:** [picture_enc.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-229)

  Источник: [encode.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-258) · [Адаптер LMX: image.lm2:68219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68219) · [encode.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-260) · [Адаптер LMX: image.lm2:68219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68219)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_112432d11545be18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2291)

  Достойная function "default", готовая к использованию «из коробки». Сохраняет удобный для анализа текстовый информационный файл вместе с изображением атласа. Параметр `names` может быть опционально NULL.

  **Форма вызова [`cp_default_save_atlas`](../../docs/core_catalog/bindings/image.lm2#L2291):**

  ```lm2
  image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
  ```

  **Реализация в заголовке:** [cute_png.h:1909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1909) · [Адаптер LMX: image.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2275)

  Источник: [cute_png.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-163) · [Адаптер LMX: image.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2275) · [cute_png.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-165) · [Адаптер LMX: image.lm2:2275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2275)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_9686327f68b1fc15).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2303)

  **Форма вызова [`cp_save_png`](../../docs/core_catalog/bindings/image.lm2#L2303):**

  ```lm2
  image\cute_png\cp_save_png(input_file_name input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1058) · [Адаптер LMX: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296)

  Источник: [cute_png.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-143) · [Адаптер LMX: image.lm2:2296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2296)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_37079dffbc2f0d45).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2391)

  Сохраняет файл PNG в memory. Когда закончите, вызовите CUTE_PNG_FREE в .data.

  **Форма вызова [`cp_save_png_to_memory`](../../docs/core_catalog/bindings/image.lm2#L2391):**

  ```lm2
  image\cute_png\cp_save_png_to_memory(input_img)
  ```

  **Реализация в заголовке:** [cute_png.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1020) · [Адаптер LMX: image.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2385)

  Источник: [cute_png.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-153) · [Адаптер LMX: image.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2385) · [cute_png.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-155) · [Адаптер LMX: image.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2385)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_6e4e61fa1afc35de).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

- [`image\lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L68963)

  Сохраните файл из buffer на диск. Внимание, если он существует, эта function перезаписывает файл без предупреждения!

  **Результат:** error code (0 означает «ОК»)

  Примечание. Имена файлов с широкими символами не поддерживаются. Для обработки таких файлов и кодирования в memory можно использовать внешний method.

  **Фрагмент исходного примера:**

  ```c
  void encodeTwoSteps(const char* filename, const unsigned char* image, unsigned width, unsigned height) {
    unsigned char* png;
    size_t pngsize;

    unsigned error = lodepng_encode32(&png, &pngsize, image, width, height);
    if(!error) lodepng_save_file(png, pngsize, filename);

    /*if there's an error, display it*/
    if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

    free(png);
  }

  ```

  Передайте имена входного и выходного файлов в аргументах команды. Лицензия примера — zlib.

  **Форма вызова [`lodepng_save_file`](../../docs/core_catalog/bindings/image.lm2#L68963):**

  ```lm2
  image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-387)

  Источник: [lodepng.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1181) · [Адаптер LMX: image.lm2:68951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68951) · [lodepng.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1192) · [Адаптер LMX: image.lm2:68951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68951)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_cb9fea4228524dbd).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1192 (lodepng: lodepng_save_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1192) · [Адаптер LMX: image.lm2:68951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68951)

- [`image\qoi_write`](../../docs/core_catalog/bindings/image.lm2#L70591)

  Закодируйте необработанные пиксели RGB или RGBA в изображение QOI и запишите его в файловую систему. Структура qoi_desc должна быть заполнена шириной, высотой изображения, количеством каналов (3 = RGB, 4 = RGBA)  и цветовым пространством.

  **Фрагмент исходного примера:**

  ```c
  int encoded = 0;
  if (STR_ENDS_WITH(argv[2], ".png")) {
          encoded = stbi_write_png(argv[2], w, h, channels, pixels, 0);
  }
  else if (STR_ENDS_WITH(argv[2], ".qoi")) {
          encoded = qoi_write(argv[2], pixels, &(qoi_desc){
                  .width = w,
                  .height = h,
                  .channels = channels,
                  .colorspace = QOI_SRGB
          });
  }

  ```

  Укажите входной файл PNG или QOI и имя результата с расширением .png или .qoi. Лицензия примера — MIT.

  **Форма вызова [`qoi_write`](../../docs/core_catalog/bindings/image.lm2#L70591):**

  ```lm2
  image\qoi\qoi_write(input_filename input_data input_desc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function возвращает 0 в случае сбоя (неверные parameter, сбой fopen или malloc) или количество byte, записанных в случае успеха.

  </details>

  **Реализация в заголовке:** [qoi.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-595) · [Адаптер LMX: image.lm2:70580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70580)

  Источник: [qoi.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-245) · [Адаптер LMX: image.lm2:70580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70580) · [qoi.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:70580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70580)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_qoi.ru.md#method-capi_fcd773a6b86139d2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: QOI (image format) (англ.)](https://en.wikipedia.org/wiki/QOI_%28image_format%29) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Исходник C: qoi.h:252 (qoi: qoi_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqoi%2Fqoi.h&lang=ru#line-252) · [Адаптер LMX: image.lm2:70580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-70580)

- [`image\stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L73970)

  **Форма вызова [`stbi_flip_vertically_on_write`](../../docs/core_catalog/bindings/image.lm2#L73970):**

  ```lm2
  image\stb\stbi_flip_vertically_on_write(input_flip_boolean)
  ```

  **Реализация в заголовке:** [stb_image_write.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-296) · [Адаптер LMX: image.lm2:73966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73966)

  Источник: [stb_image_write.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-227) · [Адаптер LMX: image.lm2:73966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73966) · [stb_image_write.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-227) · [Адаптер LMX: image.lm2:73966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73966)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_07b5de06ebbabf2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Image file format (англ.)](https://en.wikipedia.org/wiki/Image_file_format) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Растровая графика](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L74141)

  **Форма вызова [`stbi_write_bmp`](../../docs/core_catalog/bindings/image.lm2#L74141):**

  ```lm2
  image\stb\stbi_write_bmp(input_filename input_w input_h input_comp input_data)
  ```

  **Реализация в заголовке:** [stb_image_write.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-624) · [Адаптер LMX: image.lm2:74130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74130)

  Источник: [stb_image_write.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-199) · [Адаптер LMX: image.lm2:74130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e7dac00cd0de75cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L74186)

  **Форма вызова [`stbi_write_bmp_strided`](../../docs/core_catalog/bindings/image.lm2#L74186):**

  ```lm2
  image\stb\stbi_write_bmp_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-613) · [Адаптер LMX: image.lm2:74173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74173)

  Источник: [stb_image_write.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-204) · [Адаптер LMX: image.lm2:74173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_fe87935f800455ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75411)

  **Форма вызова [`stbi_write_bmp_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75411):**

  ```lm2
  image\stb\stbi_write_bmp_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-599) · [Адаптер LMX: image.lm2:75396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75396)

  Источник: [stb_image_write.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-222) · [Адаптер LMX: image.lm2:75396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_196ddfa85b99d7ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L75361)

  **Форма вызова [`stbi_write_bmp_to_func`](../../docs/core_catalog/bindings/image.lm2#L75361):**

  ```lm2
  image\stb\stbi_write_bmp_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Реализация в заголовке:** [stb_image_write.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-607) · [Адаптер LMX: image.lm2:75348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75348)

  Источник: [stb_image_write.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-217) · [Адаптер LMX: image.lm2:75348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_135b6d9467943518).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L74107)

  **Форма вызова [`stbi_write_hdr`](../../docs/core_catalog/bindings/image.lm2#L74107):**

  ```lm2
  image\stb\stbi_write_hdr(input_filename input_w input_h input_comp input_data)
  ```

  **Реализация в заголовке:** [stb_image_write.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-972) · [Адаптер LMX: image.lm2:74096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74096)

  Источник: [stb_image_write.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-201) · [Адаптер LMX: image.lm2:74096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74096)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_3abea94ea4efe8b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L74125)

  **Форма вызова [`stbi_write_hdr_strided`](../../docs/core_catalog/bindings/image.lm2#L74125):**

  ```lm2
  image\stb\stbi_write_hdr_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-961) · [Адаптер LMX: image.lm2:74112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74112)

  Источник: [stb_image_write.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-206) · [Адаптер LMX: image.lm2:74112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2150fc436d2c35e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75343)

  **Форма вызова [`stbi_write_hdr_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75343):**

  ```lm2
  image\stb\stbi_write_hdr_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-946) · [Адаптер LMX: image.lm2:75328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75328)

  Источник: [stb_image_write.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-224) · [Адаптер LMX: image.lm2:75328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_168e7d846adbfff3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L75323)

  **Форма вызова [`stbi_write_hdr_to_func`](../../docs/core_catalog/bindings/image.lm2#L75323):**

  ```lm2
  image\stb\stbi_write_hdr_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Реализация в заголовке:** [stb_image_write.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-954) · [Адаптер LMX: image.lm2:75310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75310)

  Источник: [stb_image_write.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-219) · [Адаптер LMX: image.lm2:75310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_10df3bd1855df4b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L74168)

  **Форма вызова [`stbi_write_jpg`](../../docs/core_catalog/bindings/image.lm2#L74168):**

  ```lm2
  image\stb\stbi_write_jpg(input_filename input_x input_y input_comp input_data input_quality)
  ```

  **Реализация в заголовке:** [stb_image_write.h:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1825) · [Адаптер LMX: image.lm2:74155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74155)

  Источник: [stb_image_write.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:74155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74155) · [stb_image_write.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-202) · [Адаптер LMX: image.lm2:74155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4ce20466e35d80b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L74226)

  **Форма вызова [`stbi_write_jpg_strided`](../../docs/core_catalog/bindings/image.lm2#L74226):**

  ```lm2
  image\stb\stbi_write_jpg_strided(input_filename input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  **Реализация в заголовке:** [stb_image_write.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1814) · [Адаптер LMX: image.lm2:74211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74211)

  Источник: [stb_image_write.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-207) · [Адаптер LMX: image.lm2:74211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74211) · [stb_image_write.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-207) · [Адаптер LMX: image.lm2:74211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_51941b5f51f8bb98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75455)

  **Форма вызова [`stbi_write_jpg_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75455):**

  ```lm2
  image\stb\stbi_write_jpg_strided_to_func(input_func input_context input_x input_y input_comp input_data input_stride_in_bytes input_quality)
  ```

  **Реализация в заголовке:** [stb_image_write.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1800) · [Адаптер LMX: image.lm2:75438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75438)

  Источник: [stb_image_write.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-225) · [Адаптер LMX: image.lm2:75438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75438) · [stb_image_write.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-225) · [Адаптер LMX: image.lm2:75438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a74df54f1ea5e88f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L75391)

  **Форма вызова [`stbi_write_jpg_to_func`](../../docs/core_catalog/bindings/image.lm2#L75391):**

  ```lm2
  image\stb\stbi_write_jpg_to_func(input_func input_context input_x input_y input_comp input_data input_quality)
  ```

  **Реализация в заголовке:** [stb_image_write.h:1808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1808) · [Адаптер LMX: image.lm2:75376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75376)

  Источник: [stb_image_write.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:75376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75376) · [stb_image_write.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-220) · [Адаптер LMX: image.lm2:75376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75376)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0882fbcc24af6f94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L74196)

  **Форма вызова [`stbi_write_png`](../../docs/core_catalog/bindings/image.lm2#L74196):**

  ```lm2
  image\stb\stbi_write_png(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:1403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1403) · [Адаптер LMX: image.lm2:74173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74173)

  Источник: [stb_image_write.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-198) · [Адаптер LMX: image.lm2:74173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_76cc157f49b4c6ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L75422)

  **Форма вызова [`stbi_write_png_to_func`](../../docs/core_catalog/bindings/image.lm2#L75422):**

  ```lm2
  image\stb\stbi_write_png_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-1419) · [Адаптер LMX: image.lm2:75396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75396)

  Источник: [stb_image_write.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-216) · [Адаптер LMX: image.lm2:75396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cd058da881dd03c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L74150)

  **Форма вызова [`stbi_write_tga`](../../docs/core_catalog/bindings/image.lm2#L74150):**

  ```lm2
  image\stb\stbi_write_tga(input_filename input_w input_h input_comp input_data)
  ```

  **Реализация в заголовке:** [stb_image_write.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-737) · [Адаптер LMX: image.lm2:74130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74130)

  Источник: [stb_image_write.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-200) · [Адаптер LMX: image.lm2:74130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0148f501eb511ee9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L74206)

  **Форма вызова [`stbi_write_tga_strided`](../../docs/core_catalog/bindings/image.lm2#L74206):**

  ```lm2
  image\stb\stbi_write_tga_strided(input_filename input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-726) · [Адаптер LMX: image.lm2:74173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74173)

  Источник: [stb_image_write.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-205) · [Адаптер LMX: image.lm2:74173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2f0fb5a827958057).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75433)

  **Форма вызова [`stbi_write_tga_strided_to_func`](../../docs/core_catalog/bindings/image.lm2#L75433):**

  ```lm2
  image\stb\stbi_write_tga_strided_to_func(input_func input_context input_w input_h input_comp input_data input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_image_write.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-712) · [Адаптер LMX: image.lm2:75396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75396)

  Источник: [stb_image_write.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-223) · [Адаптер LMX: image.lm2:75396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4ab832acd61d92df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L75371)

  **Форма вызова [`stbi_write_tga_to_func`](../../docs/core_catalog/bindings/image.lm2#L75371):**

  ```lm2
  image\stb\stbi_write_tga_to_func(input_func input_context input_w input_h input_comp input_data)
  ```

  **Реализация в заголовке:** [stb_image_write.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-720) · [Адаптер LMX: image.lm2:75348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75348)

  Источник: [stb_image_write.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-218) · [Адаптер LMX: image.lm2:75348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75348)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d19eab730276fe09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-encoding-picture"></a>
### Подготовка пикселей и оценка искажений

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `metric_type`, `type`, `distortion`, `result` | Метрика: 0 — PSNR, 1 — SSIM, 2 — LSIM. PictureDistortion заполняет пять оценок в dB: B, G, R, A и общую. PlaneDistortion записывает исходное distortion и вычисленную оценку result. |
| `x_step` | Расстояние между соседними сравниваемыми отсчётами в строке, в байтах. |
| `picture` | Изображение WebP для преобразования, проверки прозрачности или освобождения пикселей. |
| `background_rgb`, `colorspace`, `arg2`, `dithering` | Фоновый RGB для смешивания alpha, формат YUVA и степень dithering. У WebPPictureARGBToYUVA формат называется arg2. |
| `src`, `ref`, `src_stride`, `ref_stride`, `width`, `height` | Проверяемые и эталонные пиксели, их byte stride, размеры и расстояние между сравниваемыми отсчётами. |

- [`image\WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L67360)

  Удалите информацию о прозрачности (если она присутствует), смешав цвет с цветом фона 'background_rgb' (указанным как 24-битный триплет RGB). После этого вызова все альфа-значения сбрасываются на 0xff.

  **Форма вызова [`WebPBlendAlpha`](../../docs/core_catalog/bindings/image.lm2#L67360):**

  ```lm2
  image\libwebp\WebPBlendAlpha(input_picture input_background_rgb)
  ```

  <a id="worked-capi_9f8553d3d6c17151"></a>
  **Пример на LMX · `WebPBlendAlpha`**

  Посчитаем вызовы `WebPBlendAlpha` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\libwebp\WebPBlendAlpha(picture background_rgb)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [picture_tools_enc.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=ru#line-198)

  Источник: [encode.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-533) · [Адаптер LMX: image.lm2:67351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67351) · [encode.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-536) · [Адаптер LMX: image.lm2:67351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67351)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_9f8553d3d6c17151).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L68298)

  Вспомогательная function: учитывая плоскость ширины x высоты образцов RGBA или YUV(A), очищайте или сглаживайте образцы YUV или RGB в полностью прозрачной области, чтобы улучшить сжимаемость (хотя никаких гарантий нет).

  **Форма вызова [`WebPCleanupTransparentArea`](../../docs/core_catalog/bindings/image.lm2#L68298):**

  ```lm2
  image\libwebp\WebPCleanupTransparentArea(input_picture)
  ```

  **Реализация C:** [picture_tools_enc.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_tools_enc.c&lang=ru#line-104)

  Источник: [encode.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-523) · [Адаптер LMX: image.lm2:68292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68292) · [encode.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-526) · [Адаптер LMX: image.lm2:68292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68292)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_0660ce97ef65a01f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L67197)

  Преобразует данные изображения->argb в format YUV420A. parameter 'colorspace' устарел и должен быть равен WEBP_YUV420. По возвращении для Picture->use_argb устанавливается значение false. Обнаруживается наличие реальных непрозрачных прозрачных значений, и 'colorspace' будет соответствующим образом скорректирован. Обратите внимание, что этот method является method с потерями. Возвращает false в случае ошибки.

  **Форма вызова [`WebPPictureARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L67197):**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVA(input_picture input_arg2)
  ```

  **Реализация C:** [picture_csp_enc.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-657)

  Источник: [encode.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:67186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67186) · [encode.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-496) · [Адаптер LMX: image.lm2:67186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67186)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_3855bbfb12460cb1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L67213)

  То же, что и WebPPictureARGBToYUVA(), но преобразование выполняется с использованием псевдослучайного сглаживания с силой 'dithering' между 0.0 (без сглаживания) и 1.0 (максимальное сглаживание). Это полезно для фотографического изображения.

  **Форма вызова [`WebPPictureARGBToYUVADithered`](../../docs/core_catalog/bindings/image.lm2#L67213):**

  ```lm2
  image\libwebp\WebPPictureARGBToYUVADithered(input_picture input_colorspace input_dithering)
  ```

  **Реализация C:** [picture_csp_enc.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-652)

  Источник: [encode.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-499) · [Адаптер LMX: image.lm2:67202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67202) · [encode.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-503) · [Адаптер LMX: image.lm2:67202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67202)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_efc7ce8b34c5de44).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L67875)

  Вычислите метрику искажения PSNR, SSIM  или LSIM между двумя изображениями. Результаты находятся в dB и сохраняются в result[] в порядке B/G/R/A/All. Искажение всегда выполняется с использованием сэмплов ARGB. Следовательно, если на входе YUV(A), изображение будет внутренне преобразовано в ARGB (только для измерения).

  **Форма вызова [`WebPPictureDistortion`](../../docs/core_catalog/bindings/image.lm2#L67875):**

  ```lm2
  image\libwebp\WebPPictureDistortion(input_src input_ref input_metric_type input_result)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислите метрику искажения PSNR, SSIM  или LSIM между двумя изображениями. Результаты находятся в dB и сохраняются в result[] в порядке B/G/R/A/All. Искажение всегда выполняется с использованием сэмплов ARGB. Следовательно, если на входе YUV(A), изображение будет внутренне преобразовано в ARGB (только для измерения).

  Внимание: эта function довольно требовательна к CPU.

  </details>

  **Реализация C — варианты исходников:** [picture_psnr_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-180) · [picture_psnr_enc.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-248)

  Источник: [encode.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-419) · [Адаптер LMX: image.lm2:67861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67861) · [encode.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-424) · [Адаптер LMX: image.lm2:67861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-67861)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_2e616f07a958eee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L68306)

  Освободите memory, выделенную function WebPPictureAlloc() или WebPPictureImport*(). Обратите внимание, что эта function _not_ освобождает memory, используемую самим object 'picture'. Помимо memory (которая освобождается), все остальные field 'picture' сохраняются.

  **Форма вызова [`WebPPictureFree`](../../docs/core_catalog/bindings/image.lm2#L68306):**

  ```lm2
  image\libwebp\WebPPictureFree(input_picture)
  ```

  **Реализация C:** [picture_enc.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_enc.c&lang=ru#line-180)

  Источник: [encode.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-392) · [Адаптер LMX: image.lm2:68292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68292) · [encode.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:68292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68292)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_d68dbbff80857238).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L68376)

  Сканируйте изображение 'picture' на наличие не полностью непрозрачных значений альфа. В таком случае возвращает true. В противном случае возвращается false (указывая, что альфа-плоскость можно вообще игнорировать, например).

  **Форма вызова [`WebPPictureHasTransparency`](../../docs/core_catalog/bindings/image.lm2#L68376):**

  ```lm2
  image\libwebp\WebPPictureHasTransparency(input_picture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверка наличия непрозрачной альфа.

  </details>

  **Реализация C:** [picture_csp_enc.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-72)

  Источник: [picture_csp_enc.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-71) · [encode.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-528) · [Адаптер LMX: image.lm2:68369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68369)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_82525eb4e2140649).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L68382)

  Возвращает true, если 'picture' на самом деле является представлением и, следовательно, не владеет memory для пикселей.

  **Форма вызова [`WebPPictureIsView`](../../docs/core_catalog/bindings/image.lm2#L68382):**

  ```lm2
  image\libwebp\WebPPictureIsView(input_picture)
  ```

  **Реализация C:** [picture_rescale_enc.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_rescale_enc.c&lang=ru#line-90)

  Источник: [encode.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:68369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68369) · [encode.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-457) · [Адаптер LMX: image.lm2:68369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68369)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_b0d4e07f72c1625e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68273)

  Выполняет понижающую дискретизацию 'sharp' RGBA->YUVA420  и преобразование цветового пространства. В случае обрезки цвета понижающая дискретизация выполняется с особой осторожностью. Этот method примерно в 2 раза медленнее, чем WebPPictureARGBToYUVA(), но обеспечивает лучшее и четкое представление YUV. Возвращает false в случае ошибки.

  **Форма вызова [`WebPPictureSharpARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68273):**

  ```lm2
  image\libwebp\WebPPictureSharpARGBToYUVA(input_picture)
  ```

  **Реализация C:** [picture_csp_enc.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-661)

  Источник: [encode.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-506) · [Адаптер LMX: image.lm2:68259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68259) · [encode.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-511) · [Адаптер LMX: image.lm2:68259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68259)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_fadabf15267dc761).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68279)

  сохранено для обратной совместимости:

  **Форма вызова [`WebPPictureSmartARGBToYUVA`](../../docs/core_catalog/bindings/image.lm2#L68279):**

  ```lm2
  image\libwebp\WebPPictureSmartARGBToYUVA(input_picture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  для обратной совместимости

  </details>

  **Реализация C:** [picture_csp_enc.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-665)

  Источник: [picture_csp_enc.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-664) · [encode.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-512) · [Адаптер LMX: image.lm2:68259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68259)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_6dde8040c7426fc4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L68288)

  Преобразует изображение->yuv в изображение->argb и устанавливает для изображения->use_argb значение true. format ввода должен быть YUV_420 или YUV_420A. Преобразование из YUV420 в ARGB также несет небольшие потери. Обратите внимание, что использование этого цветового пространства не рекомендуется, если у вас есть доступ к необработанным образцам ARGB, поскольку использование YUV420 приводит к сравнительно большим потерям. Возвращает false в случае ошибки.

  **Форма вызова [`WebPPictureYUVAToARGB`](../../docs/core_catalog/bindings/image.lm2#L68288):**

  ```lm2
  image\libwebp\WebPPictureYUVAToARGB(input_picture)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------------ вызов для конвертации YUVA -> ARGB

  </details>

  **Реализация C:** [picture_csp_enc.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-672)

  Источник: [picture_csp_enc.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_csp_enc.c&lang=ru#line-669) · [encode.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-515) · [Адаптер LMX: image.lm2:68259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-68259)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_d49fe368a3e3a503).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

- [`image\WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L66404)

  Вычислите одиночное искажение для упакованных плоскостей образцов. 'src' будет сравниваться с 'ref', а необработанное искажение будет сохранено в «*distortion». Уточненная метрика (log(MSE), log(1 - ssim),...» будет сохранена в «*result». 'x_step' — это горизонтальный stride (в byte) между выборками. «src/ref_stride» — расстояние в byte между строками. Возвращает false в случае ошибки (неправильный parameter, ошибка memory allocation, ...).

  **Форма вызова [`WebPPlaneDistortion`](../../docs/core_catalog/bindings/image.lm2#L66404):**

  ```lm2
  image\libwebp\WebPPlaneDistortion(input_src input_src_stride input_ref input_ref_stride input_width input_height input_x_step input_type input_distortion input_result)
  ```

  **Реализация C — варианты исходников:** [picture_psnr_enc.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-133) · [picture_psnr_enc.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fenc%2Fpicture_psnr_enc.c&lang=ru#line-230)

  Источник: [encode.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-406) · [Адаптер LMX: image.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66379) · [encode.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibwebp%2Fsrc%2Fwebp%2Fencode.h&lang=ru#line-413) · [Адаптер LMX: image.lm2:66379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-66379)

  [Полная справка](../../docs/core_catalog/bindings/help/media_libwebp.ru.md#method-capi_efc409fc96fe2be2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: WebP](https://ru.wikipedia.org/wiki/WebP) · [Репозиторий: libwebp](https://github.com/webmproject/libwebp)

<a id="family-encoding-deflate"></a>
### Сжатие и коды Хаффмана

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `in`, `insize`, `settings` | Входные байты, их длина и настройки DEFLATE. |
| `out`, `outsize` | Адреса указателя на выходной буфер и его размера. |
| `frequencies`, `numcodes`, `lengths`, `maxbitlen` | Частоты символов, число кодов, выходные длины кодов и максимальная допустимая длина в битах. |

- [`image\lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L69170)

  Сжать buffer алгоритмом deflate. См. RFC 1951. Выходной buffer необходимо освободить после использования.

  **Форма вызова [`lodepng_deflate`](../../docs/core_catalog/bindings/image.lm2#L69170):**

  ```lm2
  image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
  ```

  **Реализация C в исходном .cpp:** [lodepng.cpp:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-2101)

  Источник: [lodepng.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1159) · [Адаптер LMX: image.lm2:69156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69156) · [lodepng.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1160) · [Адаптер LMX: image.lm2:69156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69156)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_b7e11434f67873aa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1160 (lodepng: lodepng_deflate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1160) · [Адаптер LMX: image.lm2:69156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69156)

- [`image\lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L69484)

  Найдите ограниченный по длине код Хаффмана для заданных частот. Эта function присутствует в общедоступном интерфейсе только для тестов, она используется внутри lodepng_deflate.

  **Форма вызова [`lodepng_huffman_code_lengths`](../../docs/core_catalog/bindings/image.lm2#L69484):**

  ```lm2
  image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
  ```

  <a id="worked-capi_2b3eeeea8f4cc6d0"></a>
  **Пример на LMX · `lodepng_huffman_code_lengths`**

  Для четырёх символов с известными частотами подберём коды Хаффмана длиной не более трёх битов. В `lengths` отведено четыре места.

  ```lm2
  symbols :size_t 4
  uint:
      bitLimit := 3
      status := image\lodepng\lodepng_huffman_code_lengths(lengths frequencies symbols bitLimit)
  ready :int (status = 0)
  ```

  Если `ready` равно 1, теперь каждому символу соответствует длина кода в `lengths`. Для построения кода используем эти длины.

  **Реализация C в исходном .cpp:** [lodepng.cpp:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=ru#line-934)

  Источник: [lodepng.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1152) · [Адаптер LMX: image.lm2:69471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69471) · [lodepng.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1156) · [Адаптер LMX: image.lm2:69471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69471)

  [Полная справка](../../docs/core_catalog/bindings/help/graphics_lodepng.ru.md#method-capi_2b3eeeea8f4cc6d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Исходник C: lodepng.h:1156 (lodepng: lodepng_huffman_code_lengths)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=ru#line-1156) · [Адаптер LMX: image.lm2:69471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-69471)

<a id="family-encoding-paths"></a>
### Подготовка имени файла

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `input` | Исходная строка wchar_t. |
| `buffer`, `bufferlen` | Выходной буфер UTF-8 и его ёмкость в байтах. |

- [`image\stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L74891)

  **Форма вызова [`stbiw_convert_wchar_to_utf8`](../../docs/core_catalog/bindings/image.lm2#L74891):**

  ```lm2
  image\stb\stbiw_convert_wchar_to_utf8(input_buffer input_bufferlen input_input)
  ```

  <a id="worked-capi_75c40c0af4d9dd45"></a>
  **Пример на LMX · `stbiw_convert_wchar_to_utf8`**

  Сверим ответ `stbiw_convert_wchar_to_utf8` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := image\stb\stbiw_convert_wchar_to_utf8(buffer bufferlen input)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [stb_image_write.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-338) · [Адаптер LMX: image.lm2:74875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74875)

  Источник: [stb_image_write.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-210) · [Адаптер LMX: image.lm2:74875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74875) · [stb_image_write.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_image_write.h&lang=ru#line-210) · [Адаптер LMX: image.lm2:74875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-74875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_75c40c0af4d9dd45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие изображений](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B8%D0%B7%D0%BE%D0%B1%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D0%B9) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
