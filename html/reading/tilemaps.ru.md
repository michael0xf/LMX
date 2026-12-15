<details>
<summary>Связанные материалы (6)</summary>

- [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct)
- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game)
- [Репозиторий: cute\_tiled](https://github.com/RandyGaul/cute_headers)
- [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-tilemaps) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-tilemaps)

<a id="reading-content"></a>

# Как tile map строит игровой мир из cells, layers и объектов

Tile map — карта из повторяющихся графических клеток, называемых tiles. Большой мир собирается как мозаика: немного видов клеток, много повторений. Расположение элементов хранится отдельно от их изображений.

## Клетка хранит выбор

Число в клетке указывает на изображение в tileset — общем наборе картинок для этих клеток. Один рисунок травы можно использовать в сотнях мест без отдельных копий pixels. Координаты клетки переводятся в экранное положение по правилам сетки. Кроме привычных квадратов встречаются изометрические и шестиугольные карты, поэтому формулу расположения нельзя молча считать одинаковой для всех файлов.

<a id="reading-figure-1"></a>

![Мир из повторяющихся клеток](images/tilemaps-1.ru.svg)

Повторение одинаковых цветов показывает повторное использование одного вида tile в разных местах.

<a id="reading-quote-1"></a>

> Tile-based video game, или grid-based video game, — игра, в которой игровая область состоит из небольших графических изображений, называемых tiles и расположенных в grid. Обычно они квадратные; значительно реже — прямоугольные, параллелограммные или шестиугольные. То, что экран составлен из tiles, является технической особенностью и может быть незаметно играющему человеку. Полный набор tiles, доступных в игровой области, называется tileset.

перевод [Tile-based video game, или grid-based video game, —…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).


## Слои разделяют роли

Земля, стены и украшения могут лежать в разных слоях. Объектный слой хранит, например, точку появления персонажа или область перехода. Видимая картинка и проходимость связаны правилами игры: красивый куст не обязан быть препятствием. Такое разделение позволяет менять оформление уровня, сохраняя его игровые свойства и положение служебных объектов.

<a id="reading-connection-sprites"></a>

[Sprites](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-content) помогают отделить движущихся персонажей и эффекты от регулярных клеток уровня.

<a id="reading-figure-2"></a>

![Что хранится в уровне](images/tilemaps-2.ru.svg)

Слои группируют видимые элементы и игровые объекты по их назначению.

<a id="reading-quote-2"></a>

> Ultima III и Civilization рисуют tiles программно, тогда как лабиринт исходной arcade version Pac-Man составлен из tiles, выводимых графической аппаратурой игры. Tiles позволяют разработчикам строить изображение из набора повторно используемых компонентов, вместо того чтобы рисовать всё по отдельности.

перевод [Ultima III и Civilization рисуют tiles программно, тогда…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).


## Загружать мир частями

Большую карту удобно делить на участки и рисовать лишь видимую часть. Наборы tiles и декодированные изображения требуют памяти независимо от числа видимых клеток. При загрузке проверяют ссылки на наборы, размеры и свойства слоёв. Редактор помогает строить карту, а библиотека чтения превращает сохранённое описание в данные, пригодные для игры.

<a id="reading-connection-memory"></a>

Загрузка частей мира требует отдельного решения о [memory lifetime](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-content): изображение нельзя освободить, пока его использует видимая часть карты.

<a id="reading-figure-3"></a>

![Окно видит только часть chunked world](images/tilemaps-3.ru.svg)

Тонкая сетка показывает клетки, толстые границы — chunks, а внутренняя рамка — видимую область. Для большого мира можно обрабатывать нужные chunks, сохраняя отдельный учёт памяти общих tile sets и decoded images.

<a id="reading-example-tilemaps-lmx-1"></a>

### Прочитать две клетки

json задаёт map 2 × 1 с layer [1,2], tiles 16 × 16 и пустым tilesets.

```lmx
map :@document\map\cute_tiled\cute_tiled_map_t document\map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
Standard\assert(map != 0 && map\width = 2 && map\height = 1)
Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
Standard\assert(map\layers != 0 && map\layers\data_count = 2)
Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
document\map\cute_tiled\cute_tiled_free_map(map)
```

Проверяется структура map; без tileset эти IDs ещё не дают изображения.

Пример и операции: [more\_systems\_tiled\_map.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=ru#line-8) · [document\\map\\cute\_tiled\\cute\_tiled\_load\_map\_from\_memory](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66071) · [document\\map\\cute\_tiled\\cute\_tiled\_free\_map](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66111).

<a id="reading-figure-4"></a>

![Прочитать две клетки](images/tilemaps-4.ru.svg)

Проверяется структура map; без tileset эти IDs ещё не дают изображения.

## Число в layer выбирает tile

В карте 2 × 1 из примера layer хранит [1, 2], а размер каждой клетки равен 16 × 16 pixels. Значит, геометрическая ширина карты — 32 pixels; число 2 в данных не является координатой. GID, global tile ID, выбирает tile среди tilesets данной карты. Значение 0 обозначает пустую клетку. Высшие bits GID могут хранить flips — отражения, поэтому перед поиском изображения их отделяют от номера.

<a id="reading-quote-3"></a>

> GID 0 в layer обозначает пустую клетку.

перевод [GID 0 в layer обозначает пустую клетку…](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).


<a id="reading-example-tilemaps-lmx-2"></a>

### Tiles можно собрать в atlas

Для наглядности взяты rectangles 4 × 4, 4 × 4, 8 × 2, 8 × 2.

```lmx
image\stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image\stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

Packing относится к размещению изображений, а GID — к выбору tile.

Пример и операции: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=ru#line-19) · [image\\stbrp\_init\_target](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75496) · [image\\stbrp\_pack\_rects](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75511).

<a id="reading-figure-5"></a>

![Tiles можно собрать в atlas](images/tilemaps-5.ru.svg)

Packing относится к размещению изображений, а GID — к выбору tile.

## Карта сообщает, где искать изображение

Каждый tileset имеет firstgid — первый GID, выделенный этому набору. Если firstgid равен 65, GID 72 выбирает local ID 7. Local ID отсчитывается внутри tileset, а не от начала всей карты. Для игры этой картинки недостаточно: collision layer, spawn points и правила движения имеют собственный смысл. Пример без tilesets проверяет чтение структуры; он ещё не является готовой видимой scene.

<a id="reading-example-tilemaps-lmx-3"></a>

### Проверить видимую область

first = (0,0,10,8), second = (6,3,10,10), overlap объявлен.

```lmx
Standard\assert(image\sdl\GetRectIntersection(@first @second @overlap))
Standard\assert(overlap\x = 6 && overlap\y = 3 && overlap\w = 4 && overlap\h = 5)
second\x := 20
Standard\assert(image\sdl\HasRectIntersection(@first @second) = 0)
Standard\assert(image\sdl\GetRectIntersection(@first @second @overlap) = 0)
```

Rectangle intersection полезен для viewport clipping карты.

Пример и операции: [more\_systems\_sdl\_rect\_intersection.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sdl_rect_intersection.lm3&lang=ru#line-16) · [image\\sdl\\GetRectIntersection](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-72990) · [image\\sdl\\HasRectIntersection](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73193).

<a id="reading-figure-6"></a>

![Проверить видимую область](images/tilemaps-6.ru.svg)

Rectangle intersection полезен для viewport clipping карты.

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

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Tile-based video game — перевод [Tile-based video game, или grid-based video game, —…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).

<a id="reading-source-2"></a>

2. Tile-based video game — перевод [Ultima III и Civilization рисуют tiles программно, тогда…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).

<a id="reading-source-3"></a>

3. Tiled: global tile IDs — перевод [GID 0 в layer обозначает пустую клетку…](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).

<details>
<summary>Связанные материалы (6)</summary>

- [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct)
- [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Википедия: Tile-based video game (англ.)](https://en.wikipedia.org/wiki/Tile-based_video_game)
- [Репозиторий: cute\_tiled](https://github.com/RandyGaul/cute_headers)
- [Википедия: Компьютерная игра](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B8%D0%B3%D1%80%D0%B0)

</details>


Wikipedia contributors: [Tile-based video game — авторы и история изменений](https://en.wikipedia.org/wiki/Tile-based_video_game?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Tiled contributors: [Tiled: global tile IDs](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/). [Условия источника](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
