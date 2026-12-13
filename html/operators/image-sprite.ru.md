# Спрайты

Спрайты — библиотеки cute_aseprite и cute_spritebatch.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\sprite`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_aseprite | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76025) | Загрузка Aseprite в объект ase_t с кадрами, слоями и пикселями. |
| cute_spritebatch | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76077) | Учёт атласов текстур и пакетная отрисовка спрайтов через предоставленные приложением функции управления текстурами и отправки команд. |

## Содержание

- [Упаковка прямоугольников](#purpose-packing)
- [Спрайты и анимация](#purpose-sprites)

<a id="purpose-packing"></a>
## Упаковка прямоугольников

Атлас объединяет несколько изображений в одну текстуру. Готовый атлас можно зарегистрировать заранее; координаты каждого фрагмента затем используются при построении пакетов спрайтов.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sb` | Состояние построителя пакетов спрайтов. |
| `texture_id`, `w`, `h` | Идентификатор готовой текстуры атласа и её размеры. |
| `sprites`, `sprite_count` | Массив описаний спрайтов в атласе и число описаний. |

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L76196)

  Регистрирует готовый атлас в дозаторе спрайтов. Эта function представлена ​​здесь в основном для удобства. Иногда у вас уже есть предварительно созданный атлас и вам нужен простой способ отрисовки всех спрайтов с помощью spritebatch.

  **Форма вызова [`spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L76196):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(input_sb input_texture_id input_w input_h input_sprite_count input_sprites)
  ```

  <a id="worked-capi_d9a2f8c667816cf8"></a>
  **Пример на LMX · `spritebatch_register_premade_atlas`**

  Посчитаем вызовы `spritebatch_register_premade_atlas` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(sb texture_id w h sprite_count sprites)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  С точки зрения производительности готовые атласы предоставляют еще один способ настройки производительности пакетной обработки.
  Если вы заранее знаете, что лучше внедрить готовый атлас в пакет спрайтов вместо использования `spritebatch_push`, это может быть хорошим вариантом. Например, это имеет смысл для систем рендеринга текста, которые создают собственный атлас texture шрифтов. Понять влияние на производительность может оказаться намного проще, чем заполнять `spritebatch_push` множеством уникальных глифов, используемых вкратце.

  </details>

  **Реализация в заголовке:** [cute_spritebatch.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-990) · [Адаптер LMX: image.lm2:76177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76177)

  Источник: [cute_spritebatch.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-292) · [Адаптер LMX: image.lm2:76177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76177) · [cute_spritebatch.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-301) · [Адаптер LMX: image.lm2:76177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76177)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_d9a2f8c667816cf8).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

<a id="purpose-sprites"></a>
## Спрайты и анимация

Спрайты добавляются в очередь, после чего flush передаёт собранные пакеты на рисование. Данные Aseprite содержат кадры и слои исходной анимации; их время жизни связано с загруженным документом.

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `sb`, `config` | Построитель пакетов и его настройки. |
| `sprite`, `image_id`, `w`, `h` | Добавляемый спрайт, идентификатор его изображения и размеры. |
| `generate_texture_callback`, `delete_texture_callback`, `get_pixels_callback`, `batch_callback`, `sprites_sorter_callback`, `udata` | Обработчики создания/удаления текстур, получения пикселей, вывода пакета и сортировки; udata передаётся им как данные приложения. |
| `aseprite`, `memory`, `size`, `path`, `mem_ctx` | Документ Aseprite, его источник в памяти/файле и контекст выделения памяти. |

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L76068)

  **Форма вызова [`cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L76068):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
  ```

  **Реализация в заголовке:** [cute_aseprite.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-1294) · [Адаптер LMX: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76064)

  Источник: [cute_aseprite.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-109) · [Адаптер LMX: image.lm2:76064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76064)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_eb71cc28916198ee).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L76045)

  **Форма вызова [`cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L76045):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
  ```

  **Реализация в заголовке:** [cute_aseprite.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-866) · [Адаптер LMX: image.lm2:76038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76038)

  Источник: [cute_aseprite.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-107) · [Адаптер LMX: image.lm2:76038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76038)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_b2567857a78fadec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L76059)

  **Форма вызова [`cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L76059):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
  ```

  **Реализация в заголовке:** [cute_aseprite.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-938) · [Адаптер LMX: image.lm2:76050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76050)

  Источник: [cute_aseprite.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-108) · [Адаптер LMX: image.lm2:76050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76050)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_99b452c5565428c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_aseprite_pixel"></a>
  **Прочитать слой и пиксель Aseprite**

  Дадим загрузчику небольшой файл Aseprite с одним кадром и одним слоем. Кадр длится 100 мс и содержит единственный пиксель RGBA.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "fixtures/more_systems_media.lm3"

  MoreSystemsAsepritePixel:
      return: int
      run:
          @image\sprite\cute_aseprite\ase_t: sprite := image\sprite\cute_aseprite\cute_aseprite_load_from_memory(@SystemsFixtures\aseprite[0] length(SystemsFixtures\aseprite) 0)
          Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
          Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
          Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
          Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
          Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
          image\sprite\cute_aseprite\cute_aseprite_free(sprite)
          Standard\puts("Aseprite: 1 frame, 100 ms, RGBA (23,67,101,255)")
          return: 0
  ```

  Размеры равны 1 × 1, а цвет — (23, 67, 101, 255). Освобождение объекта также освобождает его кадры и слои.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=ru&ref=main#line-1)

- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L76295)

  Очищает buffer из `spritebatch_flush` на тот случай, если вам нужно отказаться от рендеринга по какой-либо причине, например, при работе с отложенными context.

  **Форма вызова [`spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L76295):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_clear(input_sb)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1416) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288)

  Источник: [cute_spritebatch.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-266) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288) · [cute_spritebatch.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-268) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_4ed153e8708e1d06).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L76274)

  Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно.

  **Форма вызова [`spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L76274):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_defrag(input_sb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно.

  Поскольку некоторые texture перестают прорисовываться на экране, они со временем "decay". Как только достаточное количество изображений в атласе распадается, атлас удаляется, а любые изображения "live" в атласе используются для создания новых атласов. Может вызываться каждый 1/N раз, когда вызывается `spritebatch_flush`.

  </details>

  **Реализация в заголовке:** [cute_spritebatch.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1865) · [Адаптер LMX: image.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76265)

  Источник: [cute_spritebatch.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-270) · [Адаптер LMX: image.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76265) · [cute_spritebatch.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-277) · [Адаптер LMX: image.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76265)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_fecf3aa8bb805184).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L76152)

  Если совпадение с `image_id` найдено, идентификатор texture и UV-координаты ищутся и возвращаются в виде instance спрайта. Иногда это полезно для рендеринга спрайтов с помощью внешнего механизма, такого как Dear ImGui. Возвращаемый результат будет действителен до следующего вызова `spritebatch_defrag`.

  **Форма вызова [`spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L76152):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1022) · [Адаптер LMX: image.lm2:76136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76136)

  Источник: [cute_spritebatch.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-251) · [Адаптер LMX: image.lm2:76136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76136) · [cute_spritebatch.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-254) · [Адаптер LMX: image.lm2:76136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76136)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_2192b2a42c554c8c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L76284)

  Сортирует внутренние спрайты и очищает buffer, созданный `spritebatch_push`. Вызовет function `submit_batch_fn` для каждого пакета спрайтов и вернет их в виде array. Любой `image_id` в buffer `spritebatch_push`, который еще не имеет handle texture, будет запрашивать пиксели изображения через `get_pixels_fn` и запрашивать handle texture через `generate_texture_handle_fn`. Возвращает количество созданных и отправленных пакетов.

  **Форма вызова [`spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L76284):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_flush(input_sb)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1321) · [Адаптер LMX: image.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76265)

  Источник: [cute_spritebatch.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-259) · [Адаптер LMX: image.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76265) · [cute_spritebatch.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-264) · [Адаптер LMX: image.lm2:76265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76265)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_edf027e54d5ea7ce).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L76212)

  **Форма вызова [`spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L76212):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-804) · [Адаптер LMX: image.lm2:76201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76201)

  Источник: [cute_spritebatch.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-279) · [Адаптер LMX: image.lm2:76201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76201)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_a71dca423fcf2f97).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L76131)

  Полезно для повторной загрузки пикселей в GPU.

  **Форма вызова [`spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L76131):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Полезно для повторной загрузки пикселей в GPU. Делает недействительным внутренний cache для определенного спрайта. Если этот спрайт находится в атласе texture, весь атлас перекомпилируется. Если спрайт находится в одиночном buffer, воссоздается только отдельная texture. Возможно, вы захотите усилить `lonely_buffer_count_till_flush` в конфигурации `spritebatch_config_t`, если хотите часто делать спрайты недействительными — это может помочь предотвратить постоянное признание недействительными внутренних атласов и их перекомпиляцию, а вместо этого помещать ваши динамические texture в одиночный buffer.

  </details>

  **Реализация в заголовке:** [cute_spritebatch.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1837) · [Адаптер LMX: image.lm2:76120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76120)

  Источник: [cute_spritebatch.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-242) · [Адаптер LMX: image.lm2:76120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76120) · [cute_spritebatch.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-249) · [Адаптер LMX: image.lm2:76120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76120)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_65f09563ddaca1b9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L76172)

  Гарантирует, что изображение, связанное с вашим уникальным `image_id`, загружается в пакет спрайтов. Эта function делает вид, что рисует спрайт, ссылающийся на `image_id`, но на самом деле вообще не рисует. Используйте эту function в качестве оптимизации для предварительной загрузки изображений, которые, как вы знаете, будут нарисованы очень скоро, например. выполнить предварительную выборку всех десяти изображений в одной анимации, как только она начнет воспроизводиться.

  **Форма вызова [`spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L76172):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1013) · [Адаптер LMX: image.lm2:76156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76156)

  Источник: [cute_spritebatch.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-235) · [Адаптер LMX: image.lm2:76156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76156) · [cute_spritebatch.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-240) · [Адаптер LMX: image.lm2:76156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76156)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_30fa220f414eded9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L76249)

  Помещает спрайт во внутренний buffer. Никакой другой логики.

  **Форма вызова [`spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L76249):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-983) · [Адаптер LMX: image.lm2:76240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76240)

  Источник: [cute_spritebatch.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-232) · [Адаптер LMX: image.lm2:76240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76240) · [cute_spritebatch.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-233) · [Адаптер LMX: image.lm2:76240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76240)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_91dda54fc45d72ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L76235)

  Устанавливает все pointer function, первоначально определенные в структуре `config` при вызове `spritebatch_init`. Полезно, если DLL перезагружаются, заменяются местами и т. д.

  **Форма вызова [`spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L76235):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-909) · [Адаптер LMX: image.lm2:76217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76217)

  Источник: [cute_spritebatch.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-345) · [Адаптер LMX: image.lm2:76217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76217) · [cute_spritebatch.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-347) · [Адаптер LMX: image.lm2:76217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76217)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_a4cd6d1af5ae1d8f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L76260)

  Инициализирует набор хороших параметров по умолчанию. Пользователи по-прежнему должны установить четыре callback внутри `config`.

  **Форма вызова [`spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L76260):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-918) · [Адаптер LMX: image.lm2:76254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76254)

  Источник: [cute_spritebatch.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-349) · [Адаптер LMX: image.lm2:76254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76254) · [cute_spritebatch.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-351) · [Адаптер LMX: image.lm2:76254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76254)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_ae053d8d071335f5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

  <a id="scenario-more_systems_spritebatch_reuse"></a>
  **Собрать три спрайта с общей текстурой**

  Отправим в пакет три экземпляра изображения 2 × 2. Обратные вызовы предоставляют пиксели и учитывают создание, отправку и удаление текстур без графического устройства.

  ```lm3
  include: "../bindings/image.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/bundles_extra_cute_spritebatch.lm2"

  MoreSystemsSpritebatchReuse:
      return: int
      run:
          image\sprite\cute_spritebatch\spritebatch_config_t: config
          image\sprite\cute_spritebatch\spritebatch_t: batch
          image\sprite\cute_spritebatch\spritebatch_sprite_t: sprite
          SpritebatchNative\Counters: state
          Standard\memset(@sprite 0 sizeof(sprite))
          Standard\memset(@state 0 sizeof(state))
          image\sprite\cute_spritebatch\spritebatch_set_default_config(@config)
          SpritebatchNative\configureCallbacks(@config)
          Standard\assert(image\sprite\cute_spritebatch\spritebatch_init(@batch @config @state) = 0)
          sprite\image_id := 7
          sprite\w := 2
          sprite\h := 2
          int: i := 0
          while: i < 3
              image\sprite\cute_spritebatch\spritebatch_push(@batch sprite)
              i += 1
          image\sprite\cute_spritebatch\spritebatch_flush(@batch)
          Standard\assert(state\submitted = 3 && state\created = 1)
          image\sprite\cute_spritebatch\spritebatch_term(@batch)
          Standard\assert(state\freed = 1)
          Standard\puts("sprites submitted = 3; textures created/freed = 1/1")
          return: 0
  ```

  Отправлены все три спрайта, но текстура создана один раз. Завершение пакета освобождает этот единственный ресурс.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=ru&ref=main#line-1)

- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L76301)

  **Форма вызова [`spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L76301):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_term(input_sb)
  ```

  **Реализация в заголовке:** [cute_spritebatch.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-878) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288)

  Источник: [cute_spritebatch.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-280) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_5465e17ef7c86d30).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L76308)

  Увеличивает внутренние timestamp всех texture для использования в `spritebatch_defrag`.

  **Форма вызова [`spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L76308):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_tick(input_sb)
  ```

  <a id="worked-capi_14dc1957bc8d46f2"></a>
  **Пример на LMX · `spritebatch_tick`**

  Посчитаем вызовы `spritebatch_tick` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\sprite\cute_spritebatch\spritebatch_tick(sb)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [cute_spritebatch.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1300) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288)

  Источник: [cute_spritebatch.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-256) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288) · [cute_spritebatch.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-257) · [Адаптер LMX: image.lm2:76288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76288)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_14dc1957bc8d46f2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_b2567857a78fadec"></a>
### Пример на LMX · `cute_aseprite_load_from_file`

Откроем отсутствующий файл `absent.aseprite`. Передадим имя строкой C и пустой указатель на контекст, чтобы использовать обычное выделение памяти.

```lm2
OpenMissingSprite:
    const: @char: filename
    @: allocator
    return: @image\sprite\cute_aseprite\ase_t
    run:
        return: image\sprite\cute_aseprite\cute_aseprite_load_from_file(filename allocator)
```

Загрузчик возвращает пустой указатель. Прежде чем обращаться к кадрам, нужно проверить, удалось ли открыть документ.

[`cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_b2567857a78fadec) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L66)

**Практические примеры**

- [Прочитать слой и пиксель Aseprite](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#scenario-more_systems_aseprite_pixel)

<a id="example-capi_edf027e54d5ea7ce"></a>
### Пример на LMX · `spritebatch_flush`

Очередь спрайтов создана, но за кадр в неё не попало ни одного изображения. Завершим накопление команд рисования.

```lm2
FlushEmptyBatch:
    @image\sprite\cute_spritebatch\spritebatch_t: batch
    return: int
    run:
        return: image\sprite\cute_spritebatch\spritebatch_flush(batch)
```

Число отправленных групп равно 0. Для пустой очереди обработчик рисования не вызывается.

[`spritebatch_flush`](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_edf027e54d5ea7ce) · [Исходные данные](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L52) · [Проверка вызова](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L71)

**Практические примеры**

- [Собрать три спрайта с общей текстурой](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#scenario-more_systems_spritebatch_reuse)
