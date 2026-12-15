<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-tilemaps) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-tilemaps)

<details>
<summary>К разделам полной справки (18)</summary>

**bundles\_extra:cute\_tiled — справка по методам**

- [cute\_tiled\_free\_external\_tileset](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_e09e1a54bf4a5f1f)
- [cute\_tiled\_free\_map](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_b46b2bb3d9a209b6)
- [cute\_tiled\_get\_flags](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_0a9c35c8175b407f)
- [cute\_tiled\_load\_external\_tileset](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_bacd8d415d2c5c6e)
- [cute\_tiled\_load\_external\_tileset\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_f7d52b32b7b8e664)
- [cute\_tiled\_load\_map\_from\_file](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_30a34d217c53af01)
- [cute\_tiled\_load\_map\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_597aeaa91faaf2d4)
- [cute\_tiled\_reverse\_layers](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_62d9235ce830da8d)
- [cute\_tiled\_unset\_flags](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_1ff8f679298e1845)

**Картографические данные**

- [cute\_tiled\_free\_external\_tileset](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_e09e1a54bf4a5f1f)
- [cute\_tiled\_free\_map](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_b46b2bb3d9a209b6)
- [cute\_tiled\_get\_flags](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_0a9c35c8175b407f)
- [cute\_tiled\_load\_external\_tileset](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_bacd8d415d2c5c6e)
- [cute\_tiled\_load\_external\_tileset\_from\_memory](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_f7d52b32b7b8e664)
- [cute\_tiled\_load\_map\_from\_file](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_30a34d217c53af01)
- [cute\_tiled\_load\_map\_from\_memory](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_597aeaa91faaf2d4)
- [cute\_tiled\_reverse\_layers](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_62d9235ce830da8d)
- [cute\_tiled\_unset\_flags](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_1ff8f679298e1845)

</details>

<a id="reading-content"></a>

# Как tile map строит игровой мир из cells, layers и объектов

Tile map — карта из повторяющихся графических клеток, называемых tiles. Большой мир собирается как мозаика: немного видов клеток, много повторений. Расположение элементов хранится отдельно от их изображений.

## Клетка хранит выбор

Число в клетке указывает на изображение в tileset. Один рисунок травы можно использовать в сотнях мест без отдельных копий pixels. Координаты клетки переводятся в экранное положение по правилам сетки. Кроме привычных квадратов встречаются изометрические и шестиугольные карты, поэтому формулу расположения нельзя молча считать одинаковой для всех файлов.

![Мир из повторяющихся клеток](images/tilemaps-1.ru.svg)

Повторение одинаковых цветов показывает повторное использование одного вида tile в разных местах.

<a id="reading-quote-1"></a>

> Tile-based video game, или grid-based video game, — игра, в которой игровая область состоит из небольших графических изображений, называемых tiles и расположенных в grid. Обычно они квадратные; значительно реже — прямоугольные, параллелограммные или шестиугольные. То, что экран составлен из tiles, является технической особенностью и может быть незаметно играющему человеку. Полный набор tiles, доступных в игровой области, называется tileset.

[Источник: Tile-based video game](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).


## Слои разделяют роли

Земля, стены и украшения могут лежать в разных слоях. Объектный слой хранит, например, точку появления персонажа или область перехода. Видимая картинка и проходимость связаны правилами игры: красивый куст не обязан быть препятствием. Такое разделение позволяет менять оформление уровня, сохраняя его игровые свойства и положение служебных объектов.

<a id="reading-connection-sprites"></a>

[Sprites](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-content) помогают отделить движущихся персонажей и эффекты от регулярных клеток уровня.

![Что хранится в уровне](images/tilemaps-2.ru.svg)

Слои группируют видимые элементы и игровые объекты по их назначению.

<a id="reading-quote-2"></a>

> Ultima III и Civilization рисуют tiles программно, тогда как лабиринт исходной arcade version Pac-Man составлен из tiles, выводимых графической аппаратурой игры. Tiles позволяют разработчикам строить изображение из набора повторно используемых компонентов, вместо того чтобы рисовать всё по отдельности.

[Источник: Tile-based video game](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).


## Загружать мир частями

Большую карту удобно делить на участки и рисовать лишь видимую часть. Наборы tiles и декодированные изображения требуют памяти независимо от числа видимых клеток. При загрузке проверяют ссылки на наборы, размеры и свойства слоёв. Редактор помогает строить карту, а библиотека чтения превращает сохранённое описание в данные, пригодные для игры.

<a id="reading-connection-memory"></a>

Загрузка частей мира требует отдельного решения о [memory lifetime](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-content): изображение нельзя освободить, пока его использует видимая часть карты.

<a id="reading-sources"></a>

## Источники, переводы и права

<a id="reading-source-1"></a>

1. **Tile-based video game** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text), [авторы и история изменений](https://en.wikipedia.org/wiki/Tile-based_video_game?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

<a id="reading-source-2"></a>

2. **Tile-based video game** — [выбранное место статьи](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview), [авторы и история изменений](https://en.wikipedia.org/wiki/Tile-based_video_game?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Выдержка переведена с английского для LMX; технические термины сохранены. Английский оригинал доступен по ссылке на выбранное место статьи.

Новые пояснения, переводы и SVG-рисунки этой страницы подготовлены для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, перечисленные источники, лицензию и собственные изменения. Все рисунки здесь созданы заново; изображения из чужих статей не копировались.

<details>
<summary>Все связанные материалы из справки (6)</summary>

Внешние руководства, DevDocs, исходники и репозитории сохраняют собственные лицензии. DevDocs объединяет документацию разных проектов: её условия следует смотреть у соответствующего upstream. Приведённые ниже ссылки не переносят чужую документацию или код под лицензию этой страницы.

- [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct)
- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game)
- [Репозиторий: cute\_tiled](https://github.com/RandyGaul/cute_headers)
- [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0)

</details>

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-tilemaps) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-tilemaps)

<details>
<summary>К разделам полной справки (18)</summary>

**bundles\_extra:cute\_tiled — справка по методам**

- [cute\_tiled\_free\_external\_tileset](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_e09e1a54bf4a5f1f)
- [cute\_tiled\_free\_map](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_b46b2bb3d9a209b6)
- [cute\_tiled\_get\_flags](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_0a9c35c8175b407f)
- [cute\_tiled\_load\_external\_tileset](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_bacd8d415d2c5c6e)
- [cute\_tiled\_load\_external\_tileset\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_f7d52b32b7b8e664)
- [cute\_tiled\_load\_map\_from\_file](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_30a34d217c53af01)
- [cute\_tiled\_load\_map\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_597aeaa91faaf2d4)
- [cute\_tiled\_reverse\_layers](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_62d9235ce830da8d)
- [cute\_tiled\_unset\_flags](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_tiled.ru.md&lang=ru#method-capi_1ff8f679298e1845)

**Картографические данные**

- [cute\_tiled\_free\_external\_tileset](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_e09e1a54bf4a5f1f)
- [cute\_tiled\_free\_map](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_b46b2bb3d9a209b6)
- [cute\_tiled\_get\_flags](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_0a9c35c8175b407f)
- [cute\_tiled\_load\_external\_tileset](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_bacd8d415d2c5c6e)
- [cute\_tiled\_load\_external\_tileset\_from\_memory](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_f7d52b32b7b8e664)
- [cute\_tiled\_load\_map\_from\_file](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_30a34d217c53af01)
- [cute\_tiled\_load\_map\_from\_memory](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_597aeaa91faaf2d4)
- [cute\_tiled\_reverse\_layers](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_62d9235ce830da8d)
- [cute\_tiled\_unset\_flags](../read.html?doc=html/operators/document-map.ru.md&lang=ru#reading-method-capi_1ff8f679298e1845)

</details>
