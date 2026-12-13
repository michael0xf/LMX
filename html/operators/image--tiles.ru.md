# Плитки, воксели и связность

Плитки, воксели и связность — библиотеки cute_png и stb.

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `image`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| stb | [Справка](../../docs/core_catalog/bindings/base_stb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L76410) | Загрузка и обработка изображений, шрифты, геометрия и вспомогательные контейнеры. |
| cute_png | [Справка](../../docs/core_catalog/bindings/bundles_extra_cute_png.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/image.lm2#L2282) | Работа с PNG и распаковка DEFLATE. |

<a id="purpose-tiles"></a>
## Плитки, воксели и связность

Плиточная карта собирается из повторяемых фрагментов, атлас размещает фрагменты в одном изображении, а воксельная сетка хранит объём. Проверка связности отвечает на отдельный вопрос: соединены ли две клетки допустимым путём.

<a id="family-tiles-atlas"></a>
### Построение атласа

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `atlasWidth`, `atlasHeight` | Ширина и высота создаваемого атласа в пикселях. |
| `pngs`, `png_count` | Массив исходных изображений и число изображений. |
| `imgs_out` | Выходной массив описаний размещённых изображений; подготовьте запись на каждый вход. |

- [`image\cp_make_atlas`](../../docs/core_catalog/bindings/image.lm2#L2452)

  Создает изображение атласа в memory. Пиксели атласа сохраняются в возвращенном изображении. освободите пиксели, когда закончите с ними. Пользователь должен предоставить array cp_atlas_image_t для параметра `imgs`. `imgs` содержит информацию об ультрафиолетовых координатах связанного изображения в array `pngs`. Выходное изображение имеет buffer пикселей NULL на случай ошибок.

  **Форма вызова [`cp_make_atlas`](../../docs/core_catalog/bindings/image.lm2#L2452):**

  ```lm2
  image\cute_png\cp_make_atlas(input_atlasWidth input_atlasHeight input_pngs input_png_count input_imgs_out)
  ```

  <a id="worked-capi_51dcaf983d581812"></a>
  **Пример на LMX · `cp_make_atlas`**

  Соберём входные данные для `cp_make_atlas` в одном описании метода.

  ```lm2
  ReadCpMakeAtlas:
      int: atlasWidth
      int: atlasHeight
      const: @image\cute_png\cp_image_t: pngs
      int: png_count
      @image\cute_png\cp_atlas_image_t: imgs_out
      return: image\cute_png\cp_image_t
      run:
          return: image\cute_png\cp_make_atlas(atlasWidth atlasHeight pngs png_count imgs_out)
  ```

  При вызове `run` получим значение типа `cp_image_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [cute_png.h:1706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-1706) · [Адаптер LMX: image.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2434)

  Источник: [cute_png.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-157) · [Адаптер LMX: image.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2434) · [cute_png.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=ru#line-161) · [Адаптер LMX: image.lm2:2434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-2434)

  [Полная справка](../../docs/core_catalog/bindings/help/bundles_extra_cute_png.ru.md#method-capi_51dcaf983d581812).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PNG](https://ru.wikipedia.org/wiki/PNG) · [Репозиторий: cute_png](https://github.com/RandyGaul/cute_headers)

<a id="family-tiles-connect"></a>
### Связность клеток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `g`, `map`, `w`, `h` | Сетка связности, исходная карта и её размеры. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2` | Координаты клетки или двух проверяемых клеток. |
| `solid` | Признак занятой клетки при обновлении карты. |

- [`image\stbcc_get_unique_id`](../../docs/core_catalog/bindings/image.lm2#L77689)

  получить уникальный идентификатор подключенного компонента, в котором он находится; он не обязательно маленький, вам понадобится hash table или что-то еще, чтобы переназначить его (или просто используйте

  **Форма вызова [`stbcc_get_unique_id`](../../docs/core_catalog/bindings/image.lm2#L77689):**

  ```lm2
  image\stb\stbcc_get_unique_id(input_g input_x input_y)
  ```

  **Реализация в заголовке:** [stb_connected_components.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-297) · [Адаптер LMX: image.lm2:77678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77678)

  Источник: [stb_connected_components.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-133) · [Адаптер LMX: image.lm2:77678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77678) · [stb_connected_components.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-135) · [Адаптер LMX: image.lm2:77678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9c40e5826bd2e1d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_grid_sizeof`](../../docs/core_catalog/bindings/image.lm2#L78848)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Форма вызова [`stbcc_grid_sizeof`](../../docs/core_catalog/bindings/image.lm2#L78848):**

  ```lm2
  image\stb\stbcc_grid_sizeof()
  ```

  <a id="worked-capi_f4f68748e9e2c5b4"></a>
  **Пример на LMX · `stbcc_grid_sizeof`**

  Сравним результат `stbcc_grid_sizeof` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := image\stb\stbcc_grid_sizeof()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  инициализация

  вы выделяете structure данных сетки под этот размер (обратите внимание, что она будет очень большой!!!)

  </details>

  **Реализация в заголовке:** [stb_connected_components.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-583) · [Адаптер LMX: image.lm2:78842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78842)

  Источник: [stb_connected_components.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-95) · [Адаптер LMX: image.lm2:78842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78842) · [stb_connected_components.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-101) · [Адаптер LMX: image.lm2:78842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78842)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f4f68748e9e2c5b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_init_grid`](../../docs/core_catalog/bindings/image.lm2#L77740)

  инициализировать сетку, значение карты [] равно 0 = проходимо, не-0 является сплошным

  **Форма вызова [`stbcc_init_grid`](../../docs/core_catalog/bindings/image.lm2#L77740):**

  ```lm2
  image\stb\stbcc_init_grid(input_g input_map input_w input_h)
  ```

  **Реализация в заголовке:** [stb_connected_components.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-588) · [Адаптер LMX: image.lm2:77729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77729)

  Источник: [stb_connected_components.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-103) · [Адаптер LMX: image.lm2:77729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77729) · [stb_connected_components.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-104) · [Адаптер LMX: image.lm2:77729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_467a2d02c0bdd49f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/image.lm2#L77724)

  запрос, достижимы ли два квадрата сетки друг от друга

  **Форма вызова [`stbcc_query_grid_node_connection`](../../docs/core_catalog/bindings/image.lm2#L77724):**

  ```lm2
  image\stb\stbcc_query_grid_node_connection(input_g input_x1 input_y1 input_x2 input_y2)
  ```

  **Реализация в заголовке:** [stb_connected_components.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-273) · [Адаптер LMX: image.lm2:77710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77710)

  Источник: [stb_connected_components.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-116) · [Адаптер LMX: image.lm2:77710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77710) · [stb_connected_components.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-117) · [Адаптер LMX: image.lm2:77710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_10bfab31d13a94a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_update_batch_begin`](../../docs/core_catalog/bindings/image.lm2#L78969)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Форма вызова [`stbcc_update_batch_begin`](../../docs/core_catalog/bindings/image.lm2#L78969):**

  ```lm2
  image\stb\stbcc_update_batch_begin(input_g)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  бонусные function

  оберните несколько вызовов stbcc_update_grid в эти function, чтобы более эффективно вычислять несколько обновлений; не могу делать запросы внутри пакета

  </details>

  **Реализация в заголовке:** [stb_connected_components.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-570) · [Адаптер LMX: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78964)

  Источник: [stb_connected_components.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-120) · [Адаптер LMX: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78964) · [stb_connected_components.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-127) · [Адаптер LMX: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_487151b028e10e0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_update_batch_end`](../../docs/core_catalog/bindings/image.lm2#L78974)

  **Форма вызова [`stbcc_update_batch_end`](../../docs/core_catalog/bindings/image.lm2#L78974):**

  ```lm2
  image\stb\stbcc_update_batch_end(input_g)
  ```

  **Реализация в заголовке:** [stb_connected_components.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-576) · [Адаптер LMX: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78964)

  Источник: [stb_connected_components.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78964) · [stb_connected_components.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-128) · [Адаптер LMX: image.lm2:78964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_bec6d8d551a229a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_update_grid`](../../docs/core_catalog/bindings/image.lm2#L77705)

  ///////////////////////////////////////////////////////////////////////////////////////

  **Форма вызова [`stbcc_update_grid`](../../docs/core_catalog/bindings/image.lm2#L77705):**

  ```lm2
  image\stb\stbcc_update_grid(input_g input_x input_y input_solid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  основной функционал

  обновить состояние квадрата сетки, 0 = проходимо, не-0 твердое, я могу добавить пакетное обновление, если это необходимо

  </details>

  **Реализация в заголовке:** [stb_connected_components.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-529) · [Адаптер LMX: image.lm2:77694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77694)

  Источник: [stb_connected_components.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-107) · [Адаптер LMX: image.lm2:77694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77694) · [stb_connected_components.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-114) · [Адаптер LMX: image.lm2:77694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77694)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_becf28a738447ad2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbcc_query_grid_open`](../../docs/core_catalog/bindings/image.lm2#L77674)

  запросить structure данных сетки, является ли данный квадрат открытым или нет

  **Форма вызова [`stbcc_query_grid_open`](../../docs/core_catalog/bindings/image.lm2#L77674):**

  ```lm2
  image\stb\stbcc_query_grid_open(input_g input_x input_y)
  ```

  **Реализация в заголовке:** [stb_connected_components.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-292) · [Адаптер LMX: image.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77664)

  Источник: [stb_connected_components.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-130) · [Адаптер LMX: image.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77664) · [stb_connected_components.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_connected_components.h&lang=ru#line-131) · [Адаптер LMX: image.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77664)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f782f266dbbe23e2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-tiles-tiles"></a>
### Создание и использование плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `c`, `ts` | Настройки генерации и набор плиток. |
| `data`, `pixels`, `w`, `h`, `stride_in_bytes` | Пиксельные данные, размеры изображения и шаг строки в байтах. |
| `weighting` | Весовые коэффициенты выбора вариантов плиток. |

- [`image\stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/image.lm2#L77817)

  создайте набор плиток из изображения, соответствующего шаблону, созданному этой библиотекой. (вы выделяете memory для stbhw_tileset, и function заполняет ее; memory для отдельных плиток — malloc()ed). возвращает ненулевое значение в случае успеха, 0 в случае ошибки.

  **Форма вызова [`stbhw_build_tileset_from_image`](../../docs/core_catalog/bindings/image.lm2#L77817):**

  ```lm2
  image\stb\stbhw_build_tileset_from_image(input_ts input_pixels input_stride_in_bytes input_w input_h)
  ```

  **Реализация в заголовке:** [stb_herringbone_wang_tile.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-882) · [Адаптер LMX: image.lm2:77801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77801)

  Источник: [stb_herringbone_wang_tile.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-179) · [Адаптер LMX: image.lm2:77801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77801) · [stb_herringbone_wang_tile.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-183) · [Адаптер LMX: image.lm2:77801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77801)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1a428404bb9918e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbhw_free_tileset`](../../docs/core_catalog/bindings/image.lm2#L78984)

  бесплатно набор тайлов, созданный stbhw_build_tileset_from_image

  **Форма вызова [`stbhw_free_tileset`](../../docs/core_catalog/bindings/image.lm2#L78984):**

  ```lm2
  image\stb\stbhw_free_tileset(input_ts)
  ```

  **Реализация в заголовке:** [stb_herringbone_wang_tile.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-950) · [Адаптер LMX: image.lm2:78979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78979)

  Источник: [stb_herringbone_wang_tile.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-186) · [Адаптер LMX: image.lm2:78979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78979) · [stb_herringbone_wang_tile.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-187) · [Адаптер LMX: image.lm2:78979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78979)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_88cde5c564e536f0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbhw_generate_image`](../../docs/core_catalog/bindings/image.lm2#L77796)

  создать карту размером w * h пикселей (3-byte каждый) возвращает ненулевое значение в случае успеха, 0 в случае ошибки не является thread-safe (использует глобальную structure данных, чтобы избежать управления memory) взвешивание должно быть NULL, поскольку взвешивание, отличное от NULL, в настоящее время не проверено

  **Форма вызова [`stbhw_generate_image`](../../docs/core_catalog/bindings/image.lm2#L77796):**

  ```lm2
  image\stb\stbhw_generate_image(input_ts input_weighting input_pixels input_stride_in_bytes input_w input_h)
  ```

  **Реализация в заголовке:** [stb_herringbone_wang_tile.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-702) · [Адаптер LMX: image.lm2:77778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77778)

  Источник: [stb_herringbone_wang_tile.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-189) · [Адаптер LMX: image.lm2:77778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77778) · [stb_herringbone_wang_tile.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-193) · [Адаптер LMX: image.lm2:77778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77778)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8db19f06df79f425).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbhw_get_last_error`](../../docs/core_catalog/bindings/image.lm2#L78811)

  возвращает описание последней ошибки, вызванной любой function (не thread-safe)

  **Форма вызова [`stbhw_get_last_error`](../../docs/core_catalog/bindings/image.lm2#L78811):**

  ```lm2
  image\stb\stbhw_get_last_error()
  ```

  **Реализация в заголовке:** [stb_herringbone_wang_tile.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-357) · [Адаптер LMX: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78805)

  Источник: [stb_herringbone_wang_tile.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-176) · [Адаптер LMX: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78805) · [stb_herringbone_wang_tile.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-177) · [Адаптер LMX: image.lm2:78805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cacd7946fdd106cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbhw_get_template_size`](../../docs/core_catalog/bindings/image.lm2#L77754)

  вычисляет размер, необходимый для изображения шаблона

  **Форма вызова [`stbhw_get_template_size`](../../docs/core_catalog/bindings/image.lm2#L77754):**

  ```lm2
  image\stb\stbhw_get_template_size(input_c input_w input_h)
  ```

  <a id="worked-capi_0853a51ca9ccf512"></a>
  **Пример на LMX · `stbhw_get_template_size`**

  Посчитаем вызовы `stbhw_get_template_size` при обработке очередного элемента.

  ```lm2
  if: hasItem
      image\stb\stbhw_get_template_size(c w h)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация в заголовке:** [stb_herringbone_wang_tile.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-487) · [Адаптер LMX: image.lm2:77745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77745)

  Источник: [stb_herringbone_wang_tile.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-247) · [Адаптер LMX: image.lm2:77745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77745) · [stb_herringbone_wang_tile.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-248) · [Адаптер LMX: image.lm2:77745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_0853a51ca9ccf512).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbhw_make_template`](../../docs/core_catalog/bindings/image.lm2#L77773)

  генерирует изображение шаблона, предполагая, что данные имеют длину 3*w*h byte, format RGB

  **Форма вызова [`stbhw_make_template`](../../docs/core_catalog/bindings/image.lm2#L77773):**

  ```lm2
  image\stb\stbhw_make_template(input_c input_data input_w input_h input_stride_in_bytes)
  ```

  **Реализация в заголовке:** [stb_herringbone_wang_tile.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-1184) · [Адаптер LMX: image.lm2:77759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77759)

  Источник: [stb_herringbone_wang_tile.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-250) · [Адаптер LMX: image.lm2:77759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77759) · [stb_herringbone_wang_tile.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_herringbone_wang_tile.h&lang=ru#line-251) · [Адаптер LMX: image.lm2:77759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-77759)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d6e525df10f9f125).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-tiles-voxel"></a>
### Воксельные блоки и mesh

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `info`, `uniform` | uniform выбирает параметр shader, info получает сведения для его установки. |
| `mm`, `mesh` | Построитель mesh и номер извлекаемого mesh. |
| `x`, `y`, `z`, `x0`, `y0`, `z0`, `x1`, `y1`, `z1` | Координаты и границы обрабатываемого воксельного блока. |
| `buffer`, `len`, `slot` | Выходной буфер mesh, его размер и номер подключаемого буфера. |
| `x_stride_in_elements`, `y_stride_in_elements` | Шаги входной сетки по осям в элементах. |
| `transform` | Выходное преобразование mesh и описание требуемого uniform. |

- [`image\stbvox_get_buffer_count`](../../docs/core_catalog/bindings/image.lm2#L79013)

  Вызовите это, чтобы установить buffer, в который stbvox будет записывать созданную им сетку. Он может строить более одной сетки параллельно (отличается parameter 'mesh'), и каждая сетка может состоять из более чем одного buffer (отличается parameter 'slot').

  **Форма вызова [`stbvox_get_buffer_count`](../../docs/core_catalog/bindings/image.lm2#L79013):**

  ```lm2
  image\stb\stbvox_get_buffer_count(input_mm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Несколько сеток находятся под вашим контролем; используйте входную переменную 'selector', чтобы выбрать, в какую сетку будут записываться vertex каждого вокселя.
  Например, вы можете использовать это для создания отдельных сеток для непрозрачных и прозрачных данных.

  Вы можете узнать количество слотов, позвонив по номеру stbvox_get_buffer_count, как описано ниже. Значение buffer для каждого слота зависит от STBVOX_CONFIG_MODE.

  В режиме 0 и режиме 20 имеется только один слот. Данные сетки для этого слота представляют собой два чередующихся атрибута vertex: attr_vertex, один 32-bit uint, и attr_face, одиночный 32-bit uint.

  В режиме 1 и режиме 21 имеется два слота. Первый buffer должен быть в четыре раза больше второго buffer. Первый buffer содержит один атрибут vertex: 'attr_vertex', один 32-bit uint.
  Второй buffer содержит данные buffer texture (array битовых единиц 32), доступ к которым будет осуществляться через сэмплер, идентифицируемый STBVOX_UNIFORM_face_data.

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3532) · [Адаптер LMX: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79005)

  Источник: [stb_voxel_render.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-364) · [Адаптер LMX: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79005) · [stb_voxel_render.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-388) · [Адаптер LMX: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79005)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_c23a3aa620f90f15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/image.lm2#L78637)

  Возвращает количество buffer, необходимых для каждой сетки, как описано выше.

  **Форма вызова [`stbvox_get_buffer_size_per_quad`](../../docs/core_catalog/bindings/image.lm2#L78637):**

  ```lm2
  image\stb\stbvox_get_buffer_size_per_quad(input_mm input_slot)
  ```

  <a id="worked-capi_cad5b81aac518059"></a>
  **Пример на LMX · `stbvox_get_buffer_size_per_quad`**

  Соберём входные данные для `stbvox_get_buffer_size_per_quad` в одном описании метода.

  ```lm2
  ReadStbvoxGetBufferSizePerQuad:
      @image\stb\stbvox_mesh_maker: mm
      int: slot
      return: image\stb\STBVXDEC_int
      run:
          return: image\stb\stbvox_get_buffer_size_per_quad(mm slot)
  ```

  При вызове `run` получим значение типа `STBVXDEC_int`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [stb_voxel_render.h:3538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3538) · [Адаптер LMX: image.lm2:78629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78629)

  Источник: [stb_voxel_render.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-389) · [Адаптер LMX: image.lm2:78629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78629) · [stb_voxel_render.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-391) · [Адаптер LMX: image.lm2:78629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_cad5b81aac518059).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/image.lm2#L78825)

  Возвращает вершинный shader (в настоящее время только для GLSL).

  **Форма вызова [`stbvox_get_fragment_shader`](../../docs/core_catalog/bindings/image.lm2#L78825):**

  ```lm2
  image\stb\stbvox_get_fragment_shader()
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1976) · [Адаптер LMX: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78819)

  Источник: [stb_voxel_render.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-517) · [Адаптер LMX: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78819) · [stb_voxel_render.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-519) · [Адаптер LMX: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9323da8a4d91dc5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_input_description`](../../docs/core_catalog/bindings/image.lm2#L79051)

  Выбирает, в какую сетку будет выводить сетка (см. предыдущую function), если на входе не указан селектор для каждого воксела. (Сомневаюсь, что это полезно, но на всякий случай это здесь.)

  **Форма вызова [`stbvox_get_input_description`](../../docs/core_catalog/bindings/image.lm2#L79051):**

  ```lm2
  image\stb\stbvox_get_input_description(input_mm)
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3577) · [Адаптер LMX: image.lm2:79044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79044)

  Источник: [stb_voxel_render.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:79044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79044) · [stb_voxel_render.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-402) · [Адаптер LMX: image.lm2:79044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79044)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_47a5add2bf4f4318).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_quad_count`](../../docs/core_catalog/bindings/image.lm2#L78611)

  Вызовите эту function, чтобы создать данные сетки для текущего настроенного набора входных данных. Это добавляется к текущему настроенному output buffer сетки. В случае успеха возвращает 1. Если в buffer недостаточно места, он выводит столько, сколько может, и возвращает 0; вам необходимо переключить output buffer (либо вызвав stbvox_set_buffer для установки новых buffer, либо скопировав данные и вызвав stbvox_reset_buffers), а затем снова вызвать эту function, не меняя никаких входных parameter.

  **Форма вызова [`stbvox_get_quad_count`](../../docs/core_catalog/bindings/image.lm2#L78611):**

  ```lm2
  image\stb\stbvox_get_quad_count(input_mm input_mesh)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что эта function добавляет; вы можете вызывать его несколько раз, чтобы построить единую сетку. Например, Caveview использует фрагменты размером 32x32x255, но строит для него сетку, обрабатывая 32x32x16 за раз (это быстрее, поскольку повторно использует одни и те же input buffer 34x34x18 вместо input buffer 34x34x257).

  Как только вы закончите создание сетки в заданном buffer, рассмотрите следующие function:

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3572) · [Адаптер LMX: image.lm2:78600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78600)

  Источник: [stb_voxel_render.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-447) · [Адаптер LMX: image.lm2:78600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78600) · [stb_voxel_render.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-464) · [Адаптер LMX: image.lm2:78600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_894c56fd76f583d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_transform`](../../docs/core_catalog/bindings/image.lm2#L78595)

  Возвращает границы сетки в глобальных координатах. Используйте это, например. усеченная пирамида, отбраковывающая сетку. @BUG: здесь просто используются значения из stbvox_set_input_range(), поэтому, если вы строите путем добавления нескольких значений, это будет неправильно, и вам нужно установить stbvox_set_input_range() в полный размер. Однако когда-нибудь это переключится на отслеживание фактических границ *меша*.

  **Форма вызова [`stbvox_get_transform`](../../docs/core_catalog/bindings/image.lm2#L78595):**

  ```lm2
  image\stb\stbvox_get_transform(input_mm input_transform)
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:3599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3599) · [Адаптер LMX: image.lm2:78584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78584)

  Источник: [stb_voxel_render.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-485) · [Адаптер LMX: image.lm2:78584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78584) · [stb_voxel_render.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-492) · [Адаптер LMX: image.lm2:78584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78584)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_33173954bd4faaad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_uniform_info`](../../docs/core_catalog/bindings/image.lm2#L78729)

  **Форма вызова [`stbvox_get_uniform_info`](../../docs/core_catalog/bindings/image.lm2#L78729):**

  ```lm2
  image\stb\stbvox_get_uniform_info(input_info input_uniform)
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-2007) · [Адаптер LMX: image.lm2:78722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78722)

  Источник: [stb_voxel_render.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:78722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78722) · [stb_voxel_render.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-532) · [Адаптер LMX: image.lm2:78722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4e6ed1e86da81520).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/image.lm2#L78839)

  Вызовите эту function, если вы закончили работу с текущим output buffer, но хотите использовать его повторно (например, вы закончили добавление с помощью stbvox_make_mesh и скопировали данные в графический API, поэтому можете повторно использовать buffer).

  **Форма вызова [`stbvox_get_vertex_shader`](../../docs/core_catalog/bindings/image.lm2#L78839):**

  ```lm2
  image\stb\stbvox_get_vertex_shader()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ///////////////////////////////////////////////////////////////////////////

  RENDERING

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-1971) · [Адаптер LMX: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78819)

  Источник: [stb_voxel_render.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-506) · [Адаптер LMX: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78819) · [stb_voxel_render.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-516) · [Адаптер LMX: image.lm2:78819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f74867018c1588ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/image.lm2#L79031)

  ///////////////////////////////////////////////////////////////////////////

  **Форма вызова [`stbvox_init_mesh_maker`](../../docs/core_catalog/bindings/image.lm2#L79031):**

  ```lm2
  image\stb\stbvox_init_mesh_maker(input_mm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  CONFIGURATION MACROS

  #define STBVOX_CONFIG_MODE <integer>           // REQUIRED
   Настраивает общее поведение stb_voxel_render. Это может повлиять на shader, информацию об униформе и другие вещи.
  (Если вам нужно несколько режимов в одном приложении, вы можете использовать STB_VOXEL_RENDER_STATIC для создания нескольких версий в отдельных файлах, а затем обернуть их.)

  Значение режима Значение 0 Текстурированные блоки, 32-четверки byte 1 Текстурированные блоки, 20-четверки byte
  20 Нетекстурированные блоки, 32-байтовые четверки 21 Нетекстурированные блоки, 20-байтовые четверки

  #define STBVOX_CONFIG_PRECISION_Z  <integer>   // OPTIONAL
  Определяет количество bit дробной позиции для Z.
  Действительны только 0 или 1. 1 — значение по умолчанию. Если 0, то одиночная сетка имеет вдвое больший допустимый диапазон Z; например в режимах 0,1,20,21, Z в сетке может расширяться до 511 вместо 255. Однако блоки половинной высоты использовать нельзя.

  Все перечисленное ниже проверено #ifdef, поэтому значения не требуются и являются необязательными.

  STBVOX_CONFIG_BLOCKTYPE_SHORT использует unsigned значения bit 16 для 'blocktype' на входе вместо значений bit 8.

  STBVOX_CONFIG_OPENGL_MODELVIEW использует матрицу gl_ModelView, а не явную униформу.

  STBVOX_CONFIG_HLSL, а не IMPLEMENTED! Определите shader HLSL вместо shader GLSL.

  STBVOX_CONFIG_PREFER_TEXBUFFER Вместо этого многие универсальные array сохраняются в buffer texture, поэтому они могут быть больше и могут быть более эффективными на некотором оборудовании.

  STBVOX_CONFIG_LIGHTING_SIMPLE Создает простой механизм освещения с одним точечным источником света в дополнение к стандартному полуламбертному окружающему свету.

  STBVOX_CONFIG_LIGHTING Объявляет перехват function освещения; вы должны добавить function освещения в shader перед его компиляцией:
  vec3 compute_lighting(vec3 pos, vec3 норма, vec3 альбедо, vec3 окружающий); 'ambient' — это полуламбертный рассеянный свет с примененной вершинной рассеянной окклюзией.

  STBVOX_CONFIG_FOG_SMOOTHSTEP Определяет простую нереальную систему тумана, предназначенную для максимизации
  беспрепятственное расстояние обзора, при этом не выглядя слишком странно, когда предметы появляются из тумана. Настраивается с использованием дополнительного элемента array в униформе STBVOX_UNIFORM_ambient.

  STBVOX_CONFIG_FOG Определяет function тумана; вы должны добавить function тумана в shader перед его компиляцией:
  vec3 compute_fog(цвет vec3, vec3 relative_pos, float fragment_alpha);
  "color"  — входящий предварительно затуманенный цвет, fragment_alpha — значение альфа, а relative_pos — вектор от точки к камере в мировом пространстве

  STBVOX_CONFIG_DISABLE_TEX2
  Это отключает всю обработку texture 2 в shader, если вы ее не используете. В конечном итоге это можно будет заменить режимом, в котором неиспользуемые данные полностью исключаются.

  STBVOX_CONFIG_TEX1_EDGE_CLAMP
  STBVOX_CONFIG_TEX2_EDGE_CLAMP
  Если вы хотите закрепить texture по краям, а не позволять им переворачиваться, установите этот flag. По умолчанию stb_voxel_render использует перенос texture для упрощения генерации координат texture. Этот flag заставляет его делать это правильно, хотя незначительные артефакты все равно могут быть.

  STBVOX_CONFIG_ROTATION_IN_LIGHTING
  Изменяет значение входной переменной сетки 'lighting', чтобы она также сохраняла вращение; см. дальнейшее обсуждение.

  STBVOX_CONFIG_VHEIGHT_IN_LIGHTING Изменяет значение входной переменной сетки 'lighting', чтобы она также сохраняла высоту; см. дальнейшее обсуждение. Невозможно использовать одновременно эту и предыдущую переменную.

  STBVOX_CONFIG_PREMULTIPLIED_ALPHA Корректирует вычисления shader исходя из предположения, что tex1.rgba, tex2.rgba и color.rgba используют предварительно умноженные значения и что выходные данные фрагментного shader должны быть предварительно умножены.

  STBVOX_CONFIG_UNPREMULTIPLY
  Имеет смысл только в том случае, если определен STBVOX_CONFIG_PREMULTIPLIED_ALPHA.
  Изменяет описанное выше поведение так, что входные данные по-прежнему представляют собой предварительно умноженные альфа-каналы, но выходные данные фрагментного shader не являются предварительно умноженными альфа-каналами. Это необходимо, когда разрешены неединичные альфа-значения, но не выполняется альфа-смешение (например, при альфа-тестировании).

  ////////////////////////////////////////////////////////////////////////////

  MESHING

  Сетка представляет собой (обычно) небольшой кусок большого мира.
  Сети кодируют координаты, используя небольшие integer, поэтому эти координаты должны быть относительными к некоторому базовому местоположению.
  Все координаты в function ниже используют эти относительные координаты, если явно не указано иное.

  Входные данные для этапа создания сетки описаны ниже.

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3523) · [Адаптер LMX: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79025)

  Источник: [stb_voxel_render.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-247) · [Адаптер LMX: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79025) · [stb_voxel_render.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-358) · [Адаптер LMX: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_96928e739589ca31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_make_mesh`](../../docs/core_catalog/bindings/image.lm2#L79021)

  Это устанавливает диапазон значений в 3D-array для вокселей, которые преобразует генератор сетки. Нижние значения являются включенными, более высокие значения являются исключительными, поэтому (0,0,0) to (16,16,16)  генерирует данные сетки, связанные с вокселами, до (15,15,15) , но не выше.

  **Форма вызова [`stbvox_make_mesh`](../../docs/core_catalog/bindings/image.lm2#L79021):**

  ```lm2
  image\stb\stbvox_make_mesh(input_mm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Генерация сетки создает грани на границе между открытым пространством и твердым пространством, но связывает их с твердым пространством, поэтому, если (15,0,0)
   открыт и (16,0,0)  сплошной), то сетка будет содержать границу между ними, если x0 <= 16 и x1 > 16.

  Обратите внимание, что генератор сетки будет обращаться к элементам array 1 за пределами ограничений, установленных в этих parameter. Например, если вы установите ограничения (0,0,0) and (16,16,16), ), то генератор будет получать доступ ко всем вокселам между (-1,-1,-1)  и (16,16,16), ), включая (16,16,16).
  . Возможно, вам придется выполнить pointer arithmetic, чтобы это заработало.

  Например, Caveview обрабатывает фрагменты сетки размером 32x32x16, но делает это с использованием input buffer размером 34x34x18.

  Нижние пределы: x0 >= 0, y0 >= 0 и z0 >= 0.

  Верхние пределы зависят от режима, но все текущие method ограничены x1 < 127, y1 < 127, z1 < 255. Обратите внимание, что это не степени двойки; если вы хотите использовать фрагменты степени двойки (чтобы эффективно решать, в какой фрагмент попадает координата), вы ограничены максимум x1=64, y1=64, z1=128. Для классических миров в стиле Minecraft с ограниченной вертикальной протяженностью я рекомендую использовать один фрагмент на всю высоту, который ограничивает высоту блоками 255 (на один меньше, чем в Minecraft), и фрагментировать карту только по X и Y.

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3492) · [Адаптер LMX: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79005)

  Источник: [stb_voxel_render.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-416) · [Адаптер LMX: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79005) · [stb_voxel_render.h:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-446) · [Адаптер LMX: image.lm2:79005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79005)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_48c07bffc0480c33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_reset_buffers`](../../docs/core_catalog/bindings/image.lm2#L79040)

  Возвращает данные 'transform' для форм shader. Ваша задача — установить это значение в shader перед рисованием сетки. Это единственная униформа, которую необходимо менять для каждой сетки.

  **Форма вызова [`stbvox_reset_buffers`](../../docs/core_catalog/bindings/image.lm2#L79040):**

  ```lm2
  image\stb\stbvox_reset_buffers(input_mm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает данные 'transform' для форм shader. Ваша задача — установить это значение в shader перед рисованием сетки. Это единственная униформа, которую необходимо менять для каждой сетки.

  Обратите внимание, что это не матрица 3x3, а скорее масштаб для декодирования чисел с фиксированной запятой как чисел с плавающей запятой, преобразования относительно глобального пространства и специального перевода для генерации координат texture, который позволяет избежать проблем с точностью с плавающей запятой. @ TODO: в настоящее время мы добавляем глобальный перевод к vertex, а не умножаем на вид модели, но это означает, что если местоположение камеры и vertex находятся далеко от начала координат, мы теряем точность.

  Чтобы избежать этого, необходимо создать специальное представление модели с вычетом перевода (или его части).

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3543) · [Адаптер LMX: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79025)

  Источник: [stb_voxel_render.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79025) · [stb_voxel_render.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-505) · [Адаптер LMX: image.lm2:79025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-79025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_352cb68408eab05c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_buffer`](../../docs/core_catalog/bindings/image.lm2#L78717)

  Вызовите эту function, чтобы инициализировать контекстную structure создателя сетки, используемую для построения сеток. У вас должен быть один context для каждого thread, создающего сетки.

  **Форма вызова [`stbvox_set_buffer`](../../docs/core_catalog/bindings/image.lm2#L78717):**

  ```lm2
  image\stb\stbvox_set_buffer(input_mm input_mesh input_slot input_buffer input_len)
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3552) · [Адаптер LMX: image.lm2:78702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78702)

  Источник: [stb_voxel_render.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-359) · [Адаптер LMX: image.lm2:78702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78702) · [stb_voxel_render.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-363) · [Адаптер LMX: image.lm2:78702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1ff5891f545ded51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_default_mesh`](../../docs/core_catalog/bindings/image.lm2#L78625)

  Возвращает, какая часть заданного buffer будет использована для каждого квадрата. Это позволяет вам выбирать правильные относительные размеры для каждого buffer, хотя значения фиксированы в зависимости от конфигурации, выбранной вами во время компиляции, а подробности описаны в stbvox_set_buffer.

  **Форма вызова [`stbvox_set_default_mesh`](../../docs/core_catalog/bindings/image.lm2#L78625):**

  ```lm2
  image\stb\stbvox_set_default_mesh(input_mm input_mesh)
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:3567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3567) · [Адаптер LMX: image.lm2:78615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78615)

  Источник: [stb_voxel_render.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-392) · [Адаптер LMX: image.lm2:78615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78615) · [stb_voxel_render.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-397) · [Адаптер LMX: image.lm2:78615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e807f3f0c7e7629b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_input_range`](../../docs/core_catalog/bindings/image.lm2#L78697)

  Это устанавливает stride между последовательными элементами 3D-array в stbvox_input_description. Значения Z всегда сохраняются последовательно. (Предпочтительная система координат для stbvox — X вправо, Y вперед, Z вверх.)

  **Форма вызова [`stbvox_set_input_range`](../../docs/core_catalog/bindings/image.lm2#L78697):**

  ```lm2
  image\stb\stbvox_set_input_range(input_mm input_x0 input_y0 input_z0 input_x1 input_y1 input_z1)
  ```

  **Реализация в заголовке:** [stb_voxel_render.h:3582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3582) · [Адаптер LMX: image.lm2:78678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78678)

  Источник: [stb_voxel_render.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:78678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78678) · [stb_voxel_render.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-415) · [Адаптер LMX: image.lm2:78678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8bb6498540afc200).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_input_stride`](../../docs/core_catalog/bindings/image.lm2#L78654)

  Этот вызов function возвращает pointer на часть stbvox_input_description stbvox_mesh_maker (которую в противном случае следует рассматривать как непрозрачную). Вы обнуляете эту structure, затем заполняете соответствующие pointer на данные, описывающие ваш воксельный object/мир.

  **Форма вызова [`stbvox_set_input_stride`](../../docs/core_catalog/bindings/image.lm2#L78654):**

  ```lm2
  image\stb\stbvox_set_input_stride(input_mm input_x_stride_in_elements input_y_stride_in_elements)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительную документацию смотрите в описании stbvox_input_description ниже.

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3636) · [Адаптер LMX: image.lm2:78642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78642)

  Источник: [stb_voxel_render.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-403) · [Адаптер LMX: image.lm2:78642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78642) · [stb_voxel_render.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:78642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78642)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5f1ff31e3abe52cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/image.lm2#L78673)

  Возвращает количество квадратов в сетке, сгенерированной в данный момент, в мм. Это сумма всех последовательных запусков stbvox_make_mesh, добавляющихся в один и тот же buffer. 'mesh' различает несколько пользовательских сеток, доступных через 'selector' или stbvox_set_default_mesh.

  **Форма вызова [`stbvox_set_mesh_coordinates`](../../docs/core_catalog/bindings/image.lm2#L78673):**

  ```lm2
  image\stb\stbvox_set_mesh_coordinates(input_mm input_x input_y input_z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычно вы используете эту function, когда закончили построение сетки и хотите записать, как ее рисовать.

  Обратите внимание, что index buffer нет; данные, хранящиеся в buffer, должны отображаться в виде четырехугольников (например, с помощью GL_QUAD); Если ваш API не поддерживает четырехугольники, вы можете создать один index buffer, достаточно большой, чтобы отрисовать самый большой vertex buffer, и повторно использовать его для каждого рендеринга.
  (Обратите внимание, что если вы используете битовые index 32, вы будете использовать 24 byte пропускной способности на квадрат, что больше, чем byte 20 для данных сетки vertex/граней.)

  </details>

  **Реализация в заголовке:** [stb_voxel_render.h:3629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-3629) · [Адаптер LMX: image.lm2:78659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78659)

  Источник: [stb_voxel_render.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-465) · [Адаптер LMX: image.lm2:78659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78659) · [stb_voxel_render.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_voxel_render.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:78659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_7a680001d3816fa5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

<a id="family-tiles-editor"></a>
### Редактирование карты плиток

**Аргументы**

| Параметры | Назначение и использование |
| --- | --- |
| `tm`, `map_x`, `map_y`, `map_layers`, `max_x`, `max_y`, `max_tiles` | Карта редактора, её размеры, слои и ёмкость набора плиток. |
| `x`, `y`, `destx`, `desty`, `tile`, `id`, `layer`, `layermask`, `n`, `category`, `layername`, `val` | Координаты клетки, плитка, слой и изменяемое свойство. |
| `sdl_event`, `act`, `down`, `left`, `right`, `shifted`, `scrollkey`, `vscroll` | Входное событие, действие редактора и состояние клавиш/кнопок. |
| `x0`, `y0`, `x1`, `y1`, `xoffset`, `yoffset`, `xscale`, `yscale`, `spacing_x`, `spacing_y`, `palette_spacing_x`, `palette_spacing_y` | Область вывода, смещения, масштаб и расстояния между плитками карты и палитры. |
| `time_in_seconds_since_last_frame` | Время после предыдущего кадра в секундах. |

- [`image\stbte_action`](../../docs/core_catalog/bindings/image.lm2#L78306)

  **Форма вызова [`stbte_action`](../../docs/core_catalog/bindings/image.lm2#L78306):**

  ```lm2
  image\stb\stbte_action(input_tm input_act)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:4083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4083) · [Адаптер LMX: image.lm2:78300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78300)

  Источник: [stb_tilemap_editor.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:78300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78300) · [stb_tilemap_editor.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-438) · [Адаптер LMX: image.lm2:78300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_715d3351c35f2904).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_clear_map`](../../docs/core_catalog/bindings/image.lm2#L78994)

  устанавливает размеры уровня, переопределяет предыдущие значения stbte_create_map() или все, что изменил пользователь

  **Форма вызова [`stbte_clear_map`](../../docs/core_catalog/bindings/image.lm2#L78994):**

  ```lm2
  image\stb\stbte_clear_map(input_tm)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1213) · [Адаптер LMX: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78989)

  Источник: [stb_tilemap_editor.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-467) · [Адаптер LMX: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78989) · [stb_tilemap_editor.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-470) · [Адаптер LMX: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_dabac9fe3dccbdce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_create_map`](../../docs/core_catalog/bindings/image.lm2#L76647)

  /////

  **Форма вызова [`stbte_create_map`](../../docs/core_catalog/bindings/image.lm2#L76647):**

  ```lm2
  image\stb\stbte_create_map(input_map_x input_map_y input_map_layers input_spacing_x input_spacing_y input_max_tiles)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создание

  </details>

  **Реализация в заголовке:** [stb_tilemap_editor.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1007) · [Адаптер LMX: image.lm2:76631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76631)

  Источник: [stb_tilemap_editor.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-362) · [Адаптер LMX: image.lm2:76631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76631) · [stb_tilemap_editor.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-367) · [Адаптер LMX: image.lm2:76631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_511292a4e83e5d18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_define_tile`](../../docs/core_catalog/bindings/image.lm2#L78565)

  создать редактируемую тайловую карту map_x : размеры карты по горизонтали (пользователь может изменить это в редакторе), <= STBTE_MAX_TILEMAP_X map_y : размеры карты по вертикали (пользователь может изменить это в редакторе) <= STBTE_MAX_TILEMAP_Y map_layers : количество слоев для использования (фиксированное), <= STBTE_MAX_LAYERS spacing_x : начальное горизонтальное расстояние между левыми краями фрагментов карты в stb_tilemap_editor пикселей spacing_y : начальное вертикальное расстояние между верхними краями фрагментов карты в пикселях stb_tilemap_editor max_tiles : максимальное количество фрагментов, которые можно определить

  **Форма вызова [`stbte_define_tile`](../../docs/core_catalog/bindings/image.lm2#L78565):**

  ```lm2
  image\stb\stbte_define_tile(input_tm input_id input_layermask input_category)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  создать редактируемую тайловую карту map_x : размеры карты по горизонтали (пользователь может изменить это в редакторе), <= STBTE_MAX_TILEMAP_X map_y : размеры карты по вертикали (пользователь может изменить это в редакторе) <= STBTE_MAX_TILEMAP_Y map_layers : количество слоев для использования (фиксированное), <= STBTE_MAX_LAYERS spacing_x : начальное горизонтальное расстояние между левыми краями фрагментов карты в stb_tilemap_editor пикселей spacing_y : начальное вертикальное расстояние между верхними краями фрагментов карты в пикселях stb_tilemap_editor max_tiles : максимальное количество фрагментов, которые можно определить

  Если недостаточно memory, возвращается NULL.

  </details>

  **Реализация в заголовке:** [stb_tilemap_editor.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1102) · [Адаптер LMX: image.lm2:78551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78551)

  Источник: [stb_tilemap_editor.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-368) · [Адаптер LMX: image.lm2:78551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78551) · [stb_tilemap_editor.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-378) · [Адаптер LMX: image.lm2:78551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78551)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4fb3a4259d2c5406).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_draw`](../../docs/core_catalog/bindings/image.lm2#L79000)

  вызовите это один раз, чтобы установить размер; если вы измените размер, вызовите его снова

  **Форма вызова [`stbte_draw`](../../docs/core_catalog/bindings/image.lm2#L79000):**

  ```lm2
  image\stb\stbte_draw(input_tm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  //////

  каждый frame

  </details>

  **Реализация в заголовке:** [stb_tilemap_editor.h:4053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4053) · [Адаптер LMX: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78989)

  Источник: [stb_tilemap_editor.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-388) · [Адаптер LMX: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78989) · [stb_tilemap_editor.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-396) · [Адаптер LMX: image.lm2:78989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_806236b1268dae8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_get_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78534)

  /////////////

  **Форма вызова [`stbte_get_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78534):**

  ```lm2
  image\stb\stbte_get_dimensions(input_tm input_max_x input_max_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сохранить/загрузить

  format файла редактора не существует. Вам придется сохранять и загружать данные самостоятельно с помощью следующих function. Вы также можете использовать эти function для получения данных для непосредственной генерации уровней в игровом format. (Но сначала обязательно сохраните! Вы также можете периодически выполнять автоматическое сохранение во временный файл и т. д. и т. п.)

  </details>

  **Реализация в заголовке:** [stb_tilemap_editor.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1135) · [Адаптер LMX: image.lm2:78525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78525)

  Источник: [stb_tilemap_editor.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-440) · [Адаптер LMX: image.lm2:78525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78525) · [stb_tilemap_editor.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-451) · [Адаптер LMX: image.lm2:78525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a7605ed409c7cf0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_get_link`](../../docs/core_catalog/bindings/image.lm2#L78520)

  получить array свойств, связанный с плиткой по координатам x,y. это array чисел с плавающей запятой длиной STBTE_MAX_PROPERTIES; вам нужно интерпретировать слоты в соответствии с выбранной вами семантикой

  **Форма вызова [`stbte_get_link`](../../docs/core_catalog/bindings/image.lm2#L78520):**

  ```lm2
  image\stb\stbte_get_link(input_tm input_x input_y input_destx input_desty)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1157) · [Адаптер LMX: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78506)

  Источник: [stb_tilemap_editor.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-459) · [Адаптер LMX: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78506) · [stb_tilemap_editor.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-463) · [Адаптер LMX: image.lm2:78506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78506)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_af3317934b98a7f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_get_properties`](../../docs/core_catalog/bindings/image.lm2#L78362)

  возвращает array коротких фрагментов длиной 'map_layers'. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

  **Форма вызова [`stbte_get_properties`](../../docs/core_catalog/bindings/image.lm2#L78362):**

  ```lm2
  image\stb\stbte_get_properties(input_tm input_x input_y)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1149) · [Адаптер LMX: image.lm2:78351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78351)

  Источник: [stb_tilemap_editor.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-455) · [Адаптер LMX: image.lm2:78351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78351) · [stb_tilemap_editor.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-458) · [Адаптер LMX: image.lm2:78351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78351)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4a0d48d8520c0ff9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_get_tile`](../../docs/core_catalog/bindings/image.lm2#L78376)

  получить размеры уровня, так как пользователь может их менять

  **Форма вызова [`stbte_get_tile`](../../docs/core_catalog/bindings/image.lm2#L78376):**

  ```lm2
  image\stb\stbte_get_tile(input_tm input_x input_y)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1141) · [Адаптер LMX: image.lm2:78366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78366)

  Источник: [stb_tilemap_editor.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-452) · [Адаптер LMX: image.lm2:78366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78366) · [stb_tilemap_editor.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-454) · [Адаптер LMX: image.lm2:78366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_2c4cadb7c10b5f9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_button`](../../docs/core_catalog/bindings/image.lm2#L78482)

  **Форма вызова [`stbte_mouse_button`](../../docs/core_catalog/bindings/image.lm2#L78482):**

  ```lm2
  image\stb\stbte_mouse_button(input_tm input_x input_y input_right input_down input_shifted input_scrollkey)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:4067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4067) · [Адаптер LMX: image.lm2:78466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78466)

  Источник: [stb_tilemap_editor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:78466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78466) · [stb_tilemap_editor.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-411) · [Адаптер LMX: image.lm2:78466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78466)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_5fc3b37f804d5b6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_move`](../../docs/core_catalog/bindings/image.lm2#L78461)

  в противном случае подключите их явно:

  **Форма вызова [`stbte_mouse_move`](../../docs/core_catalog/bindings/image.lm2#L78461):**

  ```lm2
  image\stb\stbte_mouse_move(input_tm input_x input_y input_shifted input_scrollkey)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:4059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4059) · [Адаптер LMX: image.lm2:78448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78448)

  Источник: [stb_tilemap_editor.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-409) · [Адаптер LMX: image.lm2:78448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78448) · [stb_tilemap_editor.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-410) · [Адаптер LMX: image.lm2:78448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78448)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4d8c6aeb7b46cccf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_sdl`](../../docs/core_catalog/bindings/image.lm2#L78295)

  /////////

  **Форма вызова [`stbte_mouse_sdl`](../../docs/core_catalog/bindings/image.lm2#L78295):**

  ```lm2
  image\stb\stbte_mouse_sdl(input_tm input_sdl_event input_xscale input_yscale input_xoffset input_yoffset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  пользовательский ввод

  если вы используете SDL, вызовите следующую function для SDL_MOUSEMOTION, SDL_MOUSEBUTTONDOWN, SDL_MOUSEBUTTONUP, SDL_MOUSEWHEEL;
  . Преобразование позволяет масштабировать координаты мыши SDL до координат stb_tilemap_editor.

  </details>

  **Реализация в заголовке:** [stb_tilemap_editor.h:4114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4114) · [Адаптер LMX: image.lm2:78280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78280)

  Источник: [stb_tilemap_editor.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-400) · [Адаптер LMX: image.lm2:78280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78280) · [stb_tilemap_editor.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-407) · [Адаптер LMX: image.lm2:78280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_f6f9ee0790aaa186).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_mouse_wheel`](../../docs/core_catalog/bindings/image.lm2#L78391)

  **Форма вызова [`stbte_mouse_wheel`](../../docs/core_catalog/bindings/image.lm2#L78391):**

  ```lm2
  image\stb\stbte_mouse_wheel(input_tm input_x input_y input_vscroll)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4078) · [Адаптер LMX: image.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78381)

  Источник: [stb_tilemap_editor.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78381) · [stb_tilemap_editor.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-412) · [Адаптер LMX: image.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_6d06964fb6fff5d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_background_tile`](../../docs/core_catalog/bindings/image.lm2#L78546)

  установить ссылку, идущую от x,y к destx,desty. чтобы принудительно отключить ссылку, используйте destx=desty=-1

  **Форма вызова [`stbte_set_background_tile`](../../docs/core_catalog/bindings/image.lm2#L78546):**

  ```lm2
  image\stb\stbte_set_background_tile(input_tm input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  /////

  необязательно

  </details>

  **Реализация в заголовке:** [stb_tilemap_editor.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1067) · [Адаптер LMX: image.lm2:78539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78539)

  Источник: [stb_tilemap_editor.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-481) · [Адаптер LMX: image.lm2:78539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78539) · [stb_tilemap_editor.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-489) · [Адаптер LMX: image.lm2:78539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_9588c99fd0c14ae8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78347)

  возвращает array шорт map_layers. каждое короткое замыкание представляет собой одно из значений tile_id из define_tile или STBTE_EMPTY.

  **Форма вызова [`stbte_set_dimensions`](../../docs/core_catalog/bindings/image.lm2#L78347):**

  ```lm2
  image\stb\stbte_set_dimensions(input_tm input_max_x input_max_y)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1203) · [Адаптер LMX: image.lm2:78337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78337)

  Источник: [stb_tilemap_editor.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1200) · [Адаптер LMX: image.lm2:78337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78337) · [stb_tilemap_editor.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-466) · [Адаптер LMX: image.lm2:78337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_ec07c5eec417aa7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_display`](../../docs/core_catalog/bindings/image.lm2#L76715)

  вызовите это несколько раз для каждого тайла, чтобы установить определения тайла в редактируемую карту тайлов tm : карта тайлов, созданная stbte_create_map id : уникальный идентификатор для каждого тайла, 0 <= id < 32768 Layermask : bitmask, на каких слоях разрешена плитка: 1 = слой 0, 255 = Слои 0..7 (Обратите внимание, что на экране редактор нумерует слои от 1, а не от 0) слой 0 — самый дальний назад, слой 1 — прямо перед слоем 0 и т. д. Категория: к какой категории относится эта плитка сгруппированы в

  **Форма вызова [`stbte_set_display`](../../docs/core_catalog/bindings/image.lm2#L76715):**

  ```lm2
  image\stb\stbte_set_display(input_x0 input_y0 input_x1 input_y1)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1094) · [Адаптер LMX: image.lm2:76701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76701)

  Источник: [stb_tilemap_editor.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-379) · [Адаптер LMX: image.lm2:76701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76701) · [stb_tilemap_editor.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-387) · [Адаптер LMX: image.lm2:76701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76701)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_4df59943f9f126f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_layername`](../../docs/core_catalog/bindings/image.lm2#L78332)

  вызовите это, чтобы установить интервал между фрагментами карты и интервал между фрагментами палитры. если вы измените масштаб отображения, вызовите его еще раз (например, вы можете реализовать масштабирование карты самостоятельно)

  **Форма вызова [`stbte_set_layername`](../../docs/core_catalog/bindings/image.lm2#L78332):**

  ```lm2
  image\stb\stbte_set_layername(input_tm input_layer input_layername)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1123) · [Адаптер LMX: image.lm2:78322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78322)

  Источник: [stb_tilemap_editor.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-498) · [Адаптер LMX: image.lm2:78322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78322) · [stb_tilemap_editor.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-501) · [Адаптер LMX: image.lm2:78322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_d7c89bc5cab91b33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_link`](../../docs/core_catalog/bindings/image.lm2#L78444)

  установите значение n-го слота плитки в координатах x,y

  **Форма вызова [`stbte_set_link`](../../docs/core_catalog/bindings/image.lm2#L78444):**

  ```lm2
  image\stb\stbte_set_link(input_tm input_x input_y input_destx input_desty)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1190) · [Адаптер LMX: image.lm2:78431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78431)

  Источник: [stb_tilemap_editor.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-478) · [Адаптер LMX: image.lm2:78431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78431) · [stb_tilemap_editor.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-480) · [Адаптер LMX: image.lm2:78431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78431)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_1191b307ec9adde5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_property`](../../docs/core_catalog/bindings/image.lm2#L78409)

  плитка — это ваш tile_id из define_tile или STBTE_EMPTY

  **Форма вызова [`stbte_set_property`](../../docs/core_catalog/bindings/image.lm2#L78409):**

  ```lm2
  image\stb\stbte_set_property(input_tm input_x input_y input_n input_val)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1174) · [Адаптер LMX: image.lm2:78396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78396)

  Источник: [stb_tilemap_editor.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-475) · [Адаптер LMX: image.lm2:78396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78396) · [stb_tilemap_editor.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-477) · [Адаптер LMX: image.lm2:78396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_e09398c2769cea36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_sidewidths`](../../docs/core_catalog/bindings/image.lm2#L76627)

  выбирает плитку для заполнения нижнего слоя и используется для очистки нижних плиток; должен быть таким же ID, что и

  **Форма вызова [`stbte_set_sidewidths`](../../docs/core_catalog/bindings/image.lm2#L76627):**

  ```lm2
  image\stb\stbte_set_sidewidths(input_left input_right)
  ```

  <a id="worked-capi_eeac7db476c9d225"></a>
  **Пример на LMX · `stbte_set_sidewidths`**

  Вызовем `stbte_set_sidewidths` только при изменении настроек.

  ```lm2
  if: settingsChanged
      image\stb\stbte_set_sidewidths(left right)
      settingsChanged := 0
  ```

  При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

  **Реализация в заголовке:** [stb_tilemap_editor.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1088) · [Адаптер LMX: image.lm2:76620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76620)

  Источник: [stb_tilemap_editor.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-490) · [Адаптер LMX: image.lm2:76620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76620) · [stb_tilemap_editor.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-493) · [Адаптер LMX: image.lm2:76620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-76620)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_eeac7db476c9d225).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_spacing`](../../docs/core_catalog/bindings/image.lm2#L78427)

  вызовите это один раз, чтобы установить ширину левой и правой стороны. не вызывайте его снова, поскольку пользователь может его изменить

  **Форма вызова [`stbte_set_spacing`](../../docs/core_catalog/bindings/image.lm2#L78427):**

  ```lm2
  image\stb\stbte_set_spacing(input_tm input_spacing_x input_spacing_y input_palette_spacing_x input_palette_spacing_y)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1080) · [Адаптер LMX: image.lm2:78414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78414)

  Источник: [stb_tilemap_editor.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-494) · [Адаптер LMX: image.lm2:78414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78414) · [stb_tilemap_editor.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-497) · [Адаптер LMX: image.lm2:78414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78414)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_05f69fb1070ac321).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_set_tile`](../../docs/core_catalog/bindings/image.lm2#L78501)

  очищает карту, включая регион за пределами определенного региона, поэтому, если пользователь развернет карту, он не увидит там мусора

  **Форма вызова [`stbte_set_tile`](../../docs/core_catalog/bindings/image.lm2#L78501):**

  ```lm2
  image\stb\stbte_set_tile(input_tm input_x input_y input_layer input_tile)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-1230) · [Адаптер LMX: image.lm2:78487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78487)

  Источник: [stb_tilemap_editor.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-471) · [Адаптер LMX: image.lm2:78487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78487) · [stb_tilemap_editor.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-474) · [Адаптер LMX: image.lm2:78487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_8b7857ec52df51c1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

- [`image\stbte_tick`](../../docs/core_catalog/bindings/image.lm2#L78317)

  **Форма вызова [`stbte_tick`](../../docs/core_catalog/bindings/image.lm2#L78317):**

  ```lm2
  image\stb\stbte_tick(input_tm input_time_in_seconds_since_last_frame)
  ```

  **Реализация в заголовке:** [stb_tilemap_editor.h:4106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-4106) · [Адаптер LMX: image.lm2:78311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78311)

  Источник: [stb_tilemap_editor.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:78311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78311) · [stb_tilemap_editor.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstb%2Fstb_tilemap_editor.h&lang=ru#line-398) · [Адаптер LMX: image.lm2:78311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-78311)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stb.ru.md#method-capi_a6f92922be9c6daf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Header-only (англ.)](https://en.wikipedia.org/wiki/Header-only) · [Википедия: Библиотека (программирование)](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Репозиторий: stb](https://github.com/nothings/stb)

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
