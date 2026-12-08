# Спрайты

Спрайты — библиотеки cute_aseprite и cute_spritebatch.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image\sprite`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cute_aseprite | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76700) | Загрузка Aseprite в объект ase_t с кадрами, слоями и пикселями. |
| cute_spritebatch | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76752) | Учёт атласов текстур и пакетная отрисовка спрайтов через предоставленные приложением функции управления текстурами и отправки команд. |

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

- [`image\sprite\spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L76863)

  Регистрирует готовый атлас в дозаторе спрайтов. Эта function представлена ​​здесь в основном для удобства. Иногда у вас уже есть предварительно созданный атлас и вам нужен простой способ отрисовки всех спрайтов с помощью spritebatch.

  **Форма вызова [`spritebatch_register_premade_atlas`](../../docs/core_catalog/bindings/image.lm2#L76863):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_register_premade_atlas(input_sb input_texture_id input_w input_h input_sprite_count input_sprites)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-990)

  Источник: [cute_spritebatch.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L292) · [cute_spritebatch.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L301)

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

- [`image\sprite\cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L76743)

  **Форма вызова [`cute_aseprite_free`](../../docs/core_catalog/bindings/image.lm2#L76743):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_free(input_aseprite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_aseprite.h:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-1294)

  Источник: [cute_aseprite.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_eb71cc28916198ee).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L76720)

  **Форма вызова [`cute_aseprite_load_from_file`](../../docs/core_catalog/bindings/image.lm2#L76720):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_file(input_path input_mem_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_aseprite.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-866)

  Источник: [cute_aseprite.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_b2567857a78fadec).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L76734)

  **Форма вызова [`cute_aseprite_load_from_memory`](../../docs/core_catalog/bindings/image.lm2#L76734):**

  ```lm2
  image\sprite\cute_aseprite\cute_aseprite_load_from_memory(input_memory input_size input_mem_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_aseprite.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_aseprite.h&lang=ru#line-938)

  Источник: [cute_aseprite.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_aseprite.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md#method-capi_99b452c5565428c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_aseprite](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L76952)

  Очищает buffer из `spritebatch_flush` на тот случай, если вам нужно отказаться от рендеринга по какой-либо причине, например, при работе с отложенными context.

  **Форма вызова [`spritebatch_clear`](../../docs/core_catalog/bindings/image.lm2#L76952):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_clear(input_sb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1416)

  Источник: [cute_spritebatch.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L266) · [cute_spritebatch.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_4ed153e8708e1d06).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L76933)

  Все texture, созданные на данный момент `spritebatch_flush`, будут рассматриваться как кандидаты для создания новых внутренних атласов texture. Внутренние атласы texture сжимают изображения внутри одной texture, что значительно сокращает количество вызовов отрисовки. При создании атласа приоритет отдается последним использованным instance `image_id`, чтобы обеспечить заполнение атласов изображениями, нарисованными одновременно. Поскольку некоторые texture перестают прорисовываться на экране, они со временем "decay". Как только достаточное количество изображений в атласе распадается, атлас удаляется, а любые изображения "live" в атласе используются для создания новых атласов. Может вызываться каждый 1/N раз, когда вызывается `spritebatch_flush`.

  **Форма вызова [`spritebatch_defrag`](../../docs/core_catalog/bindings/image.lm2#L76933):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_defrag(input_sb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1865)

  Источник: [cute_spritebatch.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L270) · [cute_spritebatch.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L277)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_fecf3aa8bb805184).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L76823)

  Если совпадение с `image_id` найдено, идентификатор texture и UV-координаты ищутся и возвращаются в виде instance спрайта. Иногда это полезно для рендеринга спрайтов с помощью внешнего механизма, такого как Dear ImGui. Возвращаемый результат будет действителен до следующего вызова `spritebatch_defrag`.

  **Форма вызова [`spritebatch_fetch`](../../docs/core_catalog/bindings/image.lm2#L76823):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_fetch(input_sb input_image_id input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1022)

  Источник: [cute_spritebatch.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L251) · [cute_spritebatch.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_2192b2a42c554c8c).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L76942)

  Сортирует внутренние спрайты и очищает buffer, созданный `spritebatch_push`. Вызовет function `submit_batch_fn` для каждого пакета спрайтов и вернет их в виде array. Любой `image_id` в buffer `spritebatch_push`, который еще не имеет handle texture, будет запрашивать пиксели изображения через `get_pixels_fn` и запрашивать handle texture через `generate_texture_handle_fn`. Возвращает количество созданных и отправленных пакетов.

  **Форма вызова [`spritebatch_flush`](../../docs/core_catalog/bindings/image.lm2#L76942):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_flush(input_sb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1321)

  Источник: [cute_spritebatch.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L259) · [cute_spritebatch.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L264)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_edf027e54d5ea7ce).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L76877)

  **Форма вызова [`spritebatch_init`](../../docs/core_catalog/bindings/image.lm2#L76877):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_init(input_sb input_config input_udata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-804)

  Источник: [cute_spritebatch.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L279)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_a71dca423fcf2f97).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L76804)

  Полезно для повторной загрузки пикселей в GPU. Делает недействительным внутренний cache для определенного спрайта. Если этот спрайт находится в атласе texture, весь атлас перекомпилируется. Если спрайт находится в одиночном buffer, воссоздается только отдельная texture. Возможно, вы захотите усилить `lonely_buffer_count_till_flush` в конфигурации `spritebatch_config_t`, если хотите часто делать спрайты недействительными — это может помочь предотвратить постоянное признание недействительными внутренних атласов и их перекомпиляцию, а вместо этого помещать ваши динамические texture в одиночный buffer.

  **Форма вызова [`spritebatch_invalidate`](../../docs/core_catalog/bindings/image.lm2#L76804):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_invalidate(input_sb input_image_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1837)

  Источник: [cute_spritebatch.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L242) · [cute_spritebatch.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_65f09563ddaca1b9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L76841)

  Гарантирует, что изображение, связанное с вашим уникальным `image_id`, загружается в пакет спрайтов. Эта function делает вид, что рисует спрайт, ссылающийся на `image_id`, но на самом деле вообще не рисует. Используйте эту function в качестве оптимизации для предварительной загрузки изображений, которые, как вы знаете, будут нарисованы очень скоро, например. выполнить предварительную выборку всех десяти изображений в одной анимации, как только она начнет воспроизводиться.

  **Форма вызова [`spritebatch_prefetch`](../../docs/core_catalog/bindings/image.lm2#L76841):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_prefetch(input_sb input_image_id input_w input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1013)

  Источник: [cute_spritebatch.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L235) · [cute_spritebatch.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_30fa220f414eded9).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L76910)

  Помещает спрайт во внутренний buffer. Никакой другой логики.

  **Форма вызова [`spritebatch_push`](../../docs/core_catalog/bindings/image.lm2#L76910):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_push(input_sb input_sprite)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-983)

  Источник: [cute_spritebatch.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L232) · [cute_spritebatch.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_91dda54fc45d72ef).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L76898)

  Устанавливает все pointer function, первоначально определенные в структуре `config` при вызове `spritebatch_init`. Полезно, если DLL перезагружаются, заменяются местами и т. д.

  **Форма вызова [`spritebatch_reset_function_ptrs`](../../docs/core_catalog/bindings/image.lm2#L76898):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_reset_function_ptrs(input_sb input_batch_callback input_get_pixels_callback input_generate_texture_callback input_delete_texture_callback input_sprites_sorter_callback)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-909)

  Источник: [cute_spritebatch.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L345) · [cute_spritebatch.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_a4cd6d1af5ae1d8f).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L76920)

  Инициализирует набор хороших параметров по умолчанию. Пользователи по-прежнему должны установить четыре callback внутри `config`.

  **Форма вызова [`spritebatch_set_default_config`](../../docs/core_catalog/bindings/image.lm2#L76920):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_set_default_config(input_config)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-918)

  Источник: [cute_spritebatch.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L349) · [cute_spritebatch.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_ae053d8d071335f5).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L76957)

  **Форма вызова [`spritebatch_term`](../../docs/core_catalog/bindings/image.lm2#L76957):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_term(input_sb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-878)

  Источник: [cute_spritebatch.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_5465e17ef7c86d30).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

- [`image\sprite\spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L76963)

  Увеличивает внутренние timestamp всех texture для использования в `spritebatch_defrag`.

  **Форма вызова [`spritebatch_tick`](../../docs/core_catalog/bindings/image.lm2#L76963):**

  ```lm2
  image\sprite\cute_spritebatch\spritebatch_tick(input_sb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [cute_spritebatch.h:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_spritebatch.h&lang=ru#line-1300)

  Источник: [cute_spritebatch.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L256) · [cute_spritebatch.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_spritebatch.h#L257)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md#method-capi_14dc1957bc8d46f2).

  **По теме:** [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct) · [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29) · [Репозиторий: cute_spritebatch](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_b2567857a78fadec"></a>
### Шаблон вызова: `image\sprite\cute_aseprite_load_from_file`

Проверка, что загрузка заведомо отсутствующего файла возвращает нулевой нативный указатель на документ.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_char_ptr: path
        @: mem_ctx
        return: @image\sprite\cute_aseprite\ase_t
        run:
            return: image\sprite\cute_aseprite_load_from_file(path mem_ctx)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `path` | A zero-terminated path absent from an isolated fixture directory, for example fixture/absent.aseprite. |
| `mem_ctx` | `0` — Native null allocation context using the default allocator. |

Условия этого примера:

- Use a fixture directory where the named file is known not to exist; do not feed malformed memory to this loader because its parser contains assertions.

Проверка ожидает нативный результат: `NULL`.

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_aseprite.help.lm2#L66)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_edf027e54d5ea7ce"></a>
### Шаблон вызова: `image\sprite\spritebatch_flush`

Отправка пустого инициализированного набора и проверка отсутствия выданных пакетов.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @image\sprite\cute_spritebatch\spritebatch_t: sb
        return: int
        run:
            return: image\sprite\spritebatch_flush(sb)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `sb` | A successfully initialized spritebatch_t with zero pending input sprites, zero queued output sprites and no previously retained textures. |

Условия этого примера:

- Use spritebatch_init with a valid configuration and live synchronous callback registrations; no callback should run for this empty fixture. Terminate the batch after the test.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read the actual number of batch_callback invocations during this operation. | `0` |

[Пример LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L52) · [Проверка LMX](../../docs/core_catalog/bindings/bundles_extra_cute_spritebatch.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.
