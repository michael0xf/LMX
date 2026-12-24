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

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-tilemaps) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-tilemaps) · [Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru#reading-connection-tilemaps)

<a id="reading-content"></a>

# Как tile map строит игровой мир из cells, layers и объектов

Луг на игровом экране может состоять из сотен клеток и всего нескольких рисунков травы. Tile map хранит это расположение как карту повторяемых tiles — небольших графических элементов. Отдельный tileset содержит их изображения. Карта выбирает, какой элемент поставить в каждое место, поэтому большой мир не требует отдельной копии картинки для каждой клетки.

## Клетка хранит выбор

В клетке хранится выбор, а не готовый фрагмент экрана. Его номер указывает на tile из общего набора. Pixels — отдельные цветовые элементы изображения — могут использоваться во многих местах, оставаясь одной картинкой. Grid, сетка карты, задаёт расположение клеток; координаты клетки затем переводятся в положение на экране.

У квадратной сетки переход к соседу прост, но встречаются также изометрические и шестиугольные карты. Поэтому правила расположения читают вместе с данными. Статья ниже показывает, что принцип tile map не зависит от того, видит ли игрок границы клеток: разнообразное оформление может почти полностью скрыть повторение.

<a id="reading-figure-1"></a>

![Мир из повторяющихся клеток](images/tilemaps-1.ru.svg)

Повторение одинаковых цветов показывает повторное использование одного вида tile в разных местах.

<a id="reading-quote-1"></a>

> Tile-based video game, или grid-based video game, — игра, в которой игровая область состоит из небольших графических изображений, называемых tiles и расположенных в grid. Обычно они квадратные; значительно реже — прямоугольные, параллелограммные или шестиугольные. То, что экран составлен из tiles, является технической особенностью и может быть незаметно играющему человеку. Полный набор tiles, доступных в игровой области, называется tileset.

перевод [Tile-based video game, или grid-based video game, —…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#mw-content-text).


<a id="reading-example-measure-tilemaps"></a>

### Какой элемент нужен для третьего столбца?

Развернём две строки карты по четыре клетки в один массив. Будем считать строки и столбцы с нуля.

```lmx
columns :int 4
row :int 1
column :int 2
return: row * columns + column
```

Пропускаем четыре клетки первой строки и две во второй. Такой же расчёт работает для [координат матрицы](../read.html?doc=html/LMX_semantics_guide.ru.md&lang=ru#linear-index-example).

Полный пример: [reading\_measurements.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_measurements.lm2&lang=ru#line-16).

<a id="reading-figure-7"></a>

![Две строки одной карты](images/tilemaps-7.ru.svg)

Индекс 6 указывает на третью клетку второй строки. Перейдите к следующей и проверьте, что ещё не вышли за край.

## Слои разделяют роли

Layer — отдельный слой карты — объединяет элементы с общей ролью: землю, стены или украшения. Object layer хранит объекты с координатами и свойствами, например spawn point, место появления персонажа. Collision layer описывает препятствия для движения. Видимый куст не обязан быть препятствием, а невидимая граница может им быть.

Разделение позволяет менять рисунок уровня, сохраняя игровые правила. Исторические примеры в следующей цитате иллюстрируют другую независимость: tiles могли рисоваться программой или специальной аппаратурой. Повторное использование компонентов остаётся тем же, хотя способ вывода меняется.

<a id="reading-connection-sprites"></a>

[Sprite](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-content) — отдельное изображение с собственным положением — позволяет двигать персонажа, сохраняя обычные клетки карты на месте.

<a id="reading-connection-collisions"></a>

[Collision detection](../read.html?doc=html/reading/collisions.ru.md&lang=ru#reading-content) проверяет формы препятствий. Отдельный collision layer позволяет менять картинку стены, сохраняя её роль в движении персонажа.

<a id="reading-figure-2"></a>

![Что хранится в уровне](images/tilemaps-2.ru.svg)

Слои группируют видимые элементы и игровые объекты по их назначению.

<a id="reading-quote-2"></a>

> Ultima III и Civilization рисуют tiles программно, тогда как лабиринт исходной arcade version Pac-Man составлен из tiles, выводимых графической аппаратурой игры. Tiles позволяют разработчикам строить изображение из набора повторно используемых компонентов, вместо того чтобы рисовать всё по отдельности.

перевод [Ultima III и Civilization рисуют tiles программно, тогда…](https://en.wikipedia.org/w/index.php?title=Tile-based_video_game&oldid=1304626311#Overview).


## Загружать мир частями

Большой мир удобнее обрабатывать частями. Chunk — участок карты из группы клеток — можно загрузить или обновить отдельно. Viewport, видимая область, определяет, какие участки сейчас нужны для показа. При этом общие tilesets и decoded images, уже восстановленные из файлов изображения, тоже занимают память: число видимых клеток не описывает весь расход. [Tiled: карты без заранее заданных границ](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/). В руководстве Tiled infinite canvas означает отсутствие заранее заданных границ поля редактирования; это не обещание бесконечной памяти.

В небольшом JSON-примере — текстовом описании данных — карта имеет размер 2 × 1, её layer содержит [1, 2], а tiles имеют размеры 16 × 16 pixels. Эти числа называются GID, global tile ID: идентификаторы tiles в пределах данной карты. Пустой tilesets означает, что пример проверяет чтение структуры, но ещё не сообщает, откуда взять картинки.

<a id="reading-connection-memory"></a>

У общего изображения есть [lifetime](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-content), время допустимого использования. Пока его показывает хотя бы один участок карты, освобождать его память рано.

<a id="reading-figure-3"></a>

![Окно видит только часть chunked world](images/tilemaps-3.ru.svg)

Тонкая сетка показывает клетки, толстые границы — chunks, а внутренняя рамка — видимую область. Для большого мира можно обрабатывать нужные chunks, сохраняя отдельный учёт памяти общих tile sets и decoded images.

<a id="reading-quote-4"></a>

> Созданная карта будет иметь неограниченный canvas.

перевод [Созданная карта…](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/#:~:text=The%20map%20you%20create%20will%20have%20an%20infinite%20canvas).


<a id="reading-example-tilemaps-lmx-1"></a>

### Что записано в двух клетках карты

JSON задаёт карту 2 × 1 с layer [1,2] и клетками 16 × 16 pixels. Tilesets здесь пуст: пример позволяет увидеть структуру независимо от загрузки изображений.

```lmx
map :@document.map\cute_tiled\cute_tiled_map_t document.map\cute_tiled\cute_tiled_load_map_from_memory(@json[0] Standard\strlen(@json[0]) 0)
Standard\assert(map != 0 && map\width = 2 && map\height = 1)
Standard\assert(map\tilewidth = 16 && map\tileheight = 16)
Standard\assert(map\layers != 0 && map\layers\data_count = 2)
Standard\assert(map\layers\data[0] = 1 && map\layers\data[1] = 2)
document.map\cute_tiled\cute_tiled_free_map(map)
```

Проверяется структура map; без tileset эти IDs ещё не дают изображения.

Полный пример: [more\_systems\_tiled\_map.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tiled_map.lm3&lang=ru#line-8).

<a id="reading-figure-4"></a>

![Прочитать две клетки](images/tilemaps-4.ru.svg)

Проверяется структура map; без tileset эти IDs ещё не дают изображения.

## Как число в слое карты указывает на плитку

Теперь значения [1, 2] можно прочитать правильно: это два выбора tile, а не две координаты. Ширина такой карты равна 2 × 16 = 32 pixels. GID 0 обозначает пустую клетку, как прямо сказано в документации Tiled ниже. Высшие bits числа могут хранить flip flags — признаки отражения или другого предусмотренного форматом преобразования; перед поиском номера tile их отделяют.

Изображения выбранных tiles, в свою очередь, можно упаковать в texture atlas — общий графический лист. Packing, размещение маленьких rectangles внутри большого, экономит место и переключения изображений. Позиция tile на этом листе и его место на карте решают разные задачи; пример упаковки показывает только первую из них.

<a id="reading-quote-3"></a>

> GID 0 в layer обозначает пустую клетку.

перевод [GID 0 в layer обозначает пустую клетку…](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/#mapping-a-gid-to-a-local-tile-id).

Попробуйте заменить вторую ячейку слоя на `0`. Исчезнет одно вхождение картинки. Сама картинка останется на [общем листе](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-content), и все остальные ячейки с её номером сохранят прежний вид.


<a id="reading-example-tilemaps-lmx-2"></a>

### Атлас для набора плиток

Для упаковки подготовлены rectangles 4 × 4, 4 × 4, 8 × 2 и 8 × 2. Это размеры областей картинок, а не координаты клеток карты.

```lmx
image.stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image.stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

Packing относится к размещению изображений, а GID — к выбору tile.

Полный пример: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=ru#line-19).

<a id="reading-figure-5"></a>

![Tiles можно собрать в atlas](images/tilemaps-5.ru.svg)

Packing относится к размещению изображений, а GID — к выбору tile.

## Карта сообщает, где искать изображение

Для поиска картинки каждый tileset сообщает firstgid, первый выделенный ему GID. Если у нужного набора firstgid равен 65, то GID 72 выбирает local ID 7 — номер внутри этого набора. Сначала определяют подходящий tileset, затем вычитают его firstgid. Так карта соединяется с конкретным изображением.

Остаётся выбрать видимую часть. Clipping ограничивает рисование viewport. В последнем примере пересечение rectangles (0, 0, 10, 8) и (6, 3, 10, 10) начинается в (6, 3) и имеет размер 4 × 5. Это полезная геометрия окна просмотра; проходимость, spawn points и движение персонажа по-прежнему задаются отдельными свойствами карты.

<a id="reading-example-tilemaps-lmx-3"></a>

### Как проверить видимую область карты

first = (0,0,10,8) и second = (6,3,10,10) задают два rectangles. Объявленный overlap примет их общую область.

```lmx
Standard\assert(image.sdl\GetRectIntersection(@first @second @overlap))
Standard\assert(overlap\x = 6 && overlap\y = 3 && overlap\w = 4 && overlap\h = 5)
second\x := 20
Standard\assert(image.sdl\HasRectIntersection(@first @second) = 0)
Standard\assert(image.sdl\GetRectIntersection(@first @second @overlap) = 0)
```

Rectangle intersection полезен для viewport clipping карты.

Полный пример: [more\_systems\_sdl\_rect\_intersection.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sdl_rect_intersection.lm3&lang=ru#line-16).

<a id="reading-figure-6"></a>

![Проверить видимую область](images/tilemaps-6.ru.svg)

Rectangle intersection полезен для viewport clipping карты.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-tilemaps) · [Как sprites образуют движущуюся сцену и рисуются через batching](../read.html?doc=html/reading/sprites.ru.md&lang=ru#reading-connection-tilemaps) · [Как collision detection находит пересечения, а triangulation делит контуры](../read.html?doc=html/reading/collisions.ru.md&lang=ru#reading-connection-tilemaps)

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

<a id="reading-source-4"></a>

4. Tiled — Using Infinite Maps — перевод [Созданная карта…](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/#:~:text=The%20map%20you%20create%20will%20have%20an%20infinite%20canvas).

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

Tiled contributors: [Tiled — Using Infinite Maps](https://docs.mapeditor.org/en/stable/manual/using-infinite-maps/).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
