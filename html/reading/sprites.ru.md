<details>
<summary>Связанные материалы (6)</summary>

- [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io)
- [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array)
- [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Репозиторий: cute\_aseprite / Репозиторий: cute\_spritebatch](https://github.com/RandyGaul/cute_headers)
- [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-connection-sprites) · [Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru#reading-connection-sprites) · [Как control points задают форму spline](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-connection-sprites) · [Как frames, codec и timestamps создают движущееся изображение](../read.html?doc=html/reading/video-frames.ru.md&lang=ru#reading-connection-sprites) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-sprites)

<a id="reading-content"></a>

# Как sprites образуют движущуюся сцену и рисуются через batching

Чтобы персонаж прошёл по экрану, не нужно каждый раз рисовать его заново с нуля. Sprite — отдельная двумерная картинка, помещённая в общую сцену. Программа меняет её положение и вовремя выбирает очередной frame, кадр анимации. Из небольшого набора изображений получается много движений и множество одновременно видимых персонажей.

## Один набор рисунков — много движений

Frame может показывать один шаг, следующий — другой. Animation, последовательная смена frames по времени, повторяет цикл или переходит к новому движению. У каждого frame бывает собственная длительность. Опорная точка связывает картинку с положением персонажа: если она выбрана согласованно, смена изображения не заставит ноги внезапно подпрыгнуть. Несколько frames можно собрать в texture atlas, общий лист изображений. Texture здесь означает картинку, доступную системе рисования.

Растровый рисунок (bitmap) состоит из сетки пикселей, у каждого из которых задан цвет. Старые устройства могли накладывать такие картинки специальной аппаратурой; современный смысл sprite шире. Но в обоих случаях полезно разделять сам рисунок и его появление в сцене. Размер прозрачных полей вокруг рисунка тоже относится к размещению, даже если эти pixels не видны.

<a id="reading-figure-2"></a>

![Движение по времени](images/sprites-2.ru.svg)

Изображение и положение обновляются согласованно перед рисованием сцены.

<a id="reading-quote-1"></a>

Как определяют sprite?

> двумерное растровое изображение, включённое в более крупную сцену

перевод [двумерное растровое изображение, включённое в более крупную сцену…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

Указатель на [карте](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-content) можно оставить посередине окна, пока карта движется под ним. Для этого достаточно задавать положение указателя относительно окна, а положение объектов карты относительно её начала.


## Зачем собирать изображения в атлас текстур

У одного кадра есть две пары координат. Первая выбирает прямоугольник в общем изображении, атласе текстур (texture atlas). Вторая определяет, где показать этот прямоугольник на экране. В Godot за показ выбранной текстуры отвечает Sprite2D, элемент (node) сцены.

При изменении масштаба цвет точки часто вычисляют по соседним [пикселям](../read.html?doc=html/reading/pixels.ru.md&lang=ru#reading-content). Такую обработку называют filtering, фильтрацией. Если рядом находится совсем другой рисунок, его цвет может попасть на край кадра. Чтобы разделить рисунки, между ними оставляют промежутки (padding).

<a id="reading-figure-1"></a>

![Кадры в texture atlas](images/sprites-1.ru.svg)

Отдельные области изображения содержат кадры, на которые ссылаются sprites.

<a id="reading-quote-2"></a>

От чего зависит, сколько отдельных изображений удастся вывести одновременно?

> разные устройства поддерживают разное число спрайтов

перевод [разные устройства поддерживают разное число спрайтов…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

Пусть устройство выводит до восьми спрайтов в одной строке. Девятый спрайт может целиком помещаться на экране, но если он пересекает ту же строку, предел уже превышен.


<a id="reading-quote-4"></a>

> Node, показывающий 2D texture.

перевод [Node, показывающий…](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html#:~:text=A%20node%20that%20displays%20a%202D%20texture).


<a id="reading-quote-5"></a>

> Область для отрисовки атласа.

перевод [Область для…](https://docs.godotengine.org/en/stable/classes/class_atlastexture.html#:~:text=The%20region%20used%20to%20draw%20the%20atlas.).

Параметр region указывает на прямоугольник внутри общей картинки. Персонаж может двигаться по экрану, пока программа читает один и тот же участок атласа.


<a id="reading-example-offset-sprites"></a>

### Левый край третьего кадра

Ширина рисунка 16 пикселей, между соседними рисунками по два свободных столбца. У первого рисунка левая граница находится на нуле.

```lmx
frameWidth :int 16
gap :int 2
frameIndex :int 2
return: frameIndex * (frameWidth + gap)
```

Третий кадр занимает столбцы от 36 до 51 включительно. При нулевом промежутке он начинался бы со столбца 32. [Номер кадра](../read.html?doc=html/reading/video-frames.ru.md&lang=ru#reading-content) в обоих случаях одинаков.

Полный пример: [reading\_offsets.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_offsets.lm2&lang=ru#line-33).

<a id="reading-figure-7"></a>

![Три кадра с промежутками](images/sprites-7.ru.svg)

Числа отмечают границы в пикселях. Два узких промежутка добавляют четыре пикселя к общей ширине листа.

## Почему при пакетной отрисовке важен порядок

Одну texture можно показать во многих местах. Instance — отдельное появление общего изображения со своим положением и другими параметрами. Три instances в spritebatch-примере используют один image_id, идентификатор картинки. Callback — функция, которую библиотека вызывает для порученной ей операции, — помогает примерам подсчитать загрузки и команды.

Batching собирает совместимые команды рисования в группы, чтобы уменьшить число переключений. Но общий atlas не разрешает произвольно менять порядок: background, задний план, должен остаться за character, персонажем, а foreground — передний план — перед ним. Для полупрозрачных pixels порядок влияет и на смешанный цвет. Поэтому три отправленные картинки и одна созданная texture говорят о переиспользовании данных, а не о праве переставить все слои.

<a id="reading-connection-tilemaps"></a>

[Tile map](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-content) хранит окружение как сетку выбранных общих картинок. Sprites удобны для персонажей, которые движутся независимо от этой сетки.

<a id="reading-connection-graphics-pipeline"></a>

[Rendering pipeline](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru#reading-content) превращает подготовленные изображения и геометрию в итоговые pixels. Именно на этом пути batching должен сохранить порядок наложения sprites.

<a id="reading-figure-3"></a>

![Batching сохраняет смысл слоёв](images/sprites-3.ru.svg)

Слева дан порядок трёх слоёв, справа — их совместный результат: foreground закрывает нижнюю часть character, а background остаётся позади. Группируя draw commands, нельзя потерять этот смысл перекрытия.

<a id="reading-example-sprites-lmx-1"></a>

### Одна текстура для трёх экземпляров

Batch, группа рисуемых элементов, и callbacks уже настроены. Sprite выбирает общую картинку image_id 7 и размер 2 × 2.

```lmx
i :int 0
while: i < 3
    image.sprite\cute_spritebatch\spritebatch_push(@batch sprite)
    i += 1
image.sprite\cute_spritebatch\spritebatch_flush(@batch)
Standard\assert(state\submitted = 3 && state\created = 1)
image.sprite\cute_spritebatch\spritebatch_term(@batch)
Standard\assert(state\freed = 1)
```

Counters подтверждают три submissions и одну созданную texture.

Полный пример: [more\_systems\_spritebatch\_reuse.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=ru#line-20).

<a id="reading-figure-4"></a>

![Три instances, одна texture](images/sprites-4.ru.svg)

Counters подтверждают три submissions и одну созданную texture.

## Как разместить изображения в атласе

Теперь можно вернуться к самому общему листу. Atlas packing размещает rectangles так, чтобы они помещались в заданные границы и не перекрывали друг друга. У конкретного packer, алгоритма упаковки, есть ограничения: например, stb_rect_pack не поворачивает входные rectangles. Цитата из его исходного файла уточняет это до примера.

Два rectangles 4 × 4 и два 8 × 2 помещаются в atlas 8 × 8. Рисунок показывает один допустимый вариант, а не обещание, что библиотека выберет именно такие координаты. После упаковки каждый sprite должен получить фактическую область своего изображения. Его положение в мире от перестановки областей atlas не меняется.

<a id="reading-connection-memory"></a>

Общий atlas требует общего понимания [lifetime](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-content), времени допустимого использования: пока sprites ссылаются на его изображения, texture должна оставаться доступной.

<a id="reading-quote-3"></a>

> Подходит, например, для упаковки rectangular textures в atlas. Поворот не выполняется.

перевод [Подходит, например, для упаковки rectangular textures в atlas…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).

У [упаковки](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#purpose-packing) есть простая проверка. Прямоугольник 3 × 5 занимает всего 15 ячеек, а на листе 5 × 4 их 20. И всё же он не поместится без поворота. Даже для одной картинки общей площади недостаточно, чтобы принять решение.


<a id="reading-example-sprites-lmx-2"></a>

### Четыре прямоугольника в атласе

В items подготовлены два rectangles 4 × 4 и два 8 × 2. Память nodes для работы packer уже выделена.

```lmx
image.stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image.stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

Рисунок показывает допустимую упаковку, а не обещанный порядок API.

Полный пример: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=ru#line-19).

<a id="reading-figure-5"></a>

![Четыре rectangles в atlas](images/sprites-5.ru.svg)

Рисунок показывает допустимую упаковку, а не обещанный порядок API.

## Место на листе и время на экране

Упаковка решает вопрос места, а animation — вопрос времени. Маленький Aseprite fixture, заранее подготовленный файл для примера, содержит один frame длительностью 100 ms. Его единственный pixel записан как RGBA: red, green, blue и alpha, значение непрозрачности. Четыре компонента равны (23, 67, 101, 255).

При нескольких frames программа читает длительности из данных и выбирает изображение по прошедшему времени. Вызов draw, команды рисования, сам по себе не означает одинакового временного шага. Так разделяются три независимые вещи: pixels хранят внешний вид, atlas — место хранения, а время и положение instances создают движение.

<a id="reading-connection-splines"></a>

Положение sprite можно провести по [spline, кривой из участков](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-content). Easing, правило темпа движения, связывает путь со временем независимо от смены изображений.

<a id="reading-connection-video-frames"></a>

У [video frames](../read.html?doc=html/reading/video-frames.ru.md&lang=ru#reading-content) тоже есть время показа. Кадры sprite animation могут храниться иначе, но выбор картинки по времени так же нельзя подменить числом вызовов рисования.

<a id="reading-example-sprites-lmx-3"></a>

### У каждого кадра своя длительность

SystemsFixtures предоставляет маленький Aseprite fixture с одним frame. Из него извлекаются длительность и значения pixel.

```lmx
sprite :@image.sprite\cute_aseprite\ase_t image.sprite\cute_aseprite\cute_aseprite_load_from_memory(@(SystemsFixtures\aseprite[0]) length(SystemsFixtures\aseprite) 0)
Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
image.sprite\cute_aseprite\cute_aseprite_free(sprite)
```

Один frame длится 100 ms и содержит pixel RGBA (23,67,101,255).

Полный пример: [more\_systems\_aseprite\_pixel.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=ru#line-8).

<a id="reading-figure-6"></a>

![Frame хранит собственное время](images/sprites-6.ru.svg)

Один frame длится 100 ms и содержит pixel RGBA (23,67,101,255).

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-connection-sprites) · [Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru#reading-connection-sprites) · [Как control points задают форму spline](../read.html?doc=html/reading/splines.ru.md&lang=ru#reading-connection-sprites) · [Как frames, codec и timestamps создают движущееся изображение](../read.html?doc=html/reading/video-frames.ru.md&lang=ru#reading-connection-sprites) · [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-sprites)

<details>
<summary>К разделам полной справки (32)</summary>

**bundles\_extra:cute\_aseprite — справка по методам**

- [cute\_aseprite\_free](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md&lang=ru#method-capi_eb71cc28916198ee)
- [cute\_aseprite\_load\_from\_file](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md&lang=ru#method-capi_b2567857a78fadec)
- [cute\_aseprite\_load\_from\_memory](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_aseprite.ru.md&lang=ru#method-capi_99b452c5565428c3)

**bundles\_extra:cute\_spritebatch — справка по методам**

- [spritebatch\_clear](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_4ed153e8708e1d06)
- [spritebatch\_defrag](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_fecf3aa8bb805184)
- [spritebatch\_fetch](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_2192b2a42c554c8c)
- [spritebatch\_flush](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_edf027e54d5ea7ce)
- [spritebatch\_init](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_a71dca423fcf2f97)
- [spritebatch\_invalidate](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_65f09563ddaca1b9)
- [spritebatch\_prefetch](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_30fa220f414eded9)
- [spritebatch\_push](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_91dda54fc45d72ef)
- [spritebatch\_register\_premade\_atlas](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_d9a2f8c667816cf8)
- [spritebatch\_reset\_function\_ptrs](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_a4cd6d1af5ae1d8f)
- [spritebatch\_set\_default\_config](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_ae053d8d071335f5)
- [spritebatch\_term](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_5465e17ef7c86d30)
- [spritebatch\_tick](../read.html?doc=docs/core_catalog/bindings/help/bundles_extra_cute_spritebatch.ru.md&lang=ru#method-capi_14dc1957bc8d46f2)

**Спрайты**

- [spritebatch\_register\_premade\_atlas](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_d9a2f8c667816cf8)
- [cute\_aseprite\_free](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_eb71cc28916198ee)
- [cute\_aseprite\_load\_from\_file](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_b2567857a78fadec)
- [cute\_aseprite\_load\_from\_memory](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_99b452c5565428c3)
- [spritebatch\_clear](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_4ed153e8708e1d06)
- [spritebatch\_defrag](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_fecf3aa8bb805184)
- [spritebatch\_fetch](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_2192b2a42c554c8c)
- [spritebatch\_flush](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_edf027e54d5ea7ce)
- [spritebatch\_init](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_a71dca423fcf2f97)
- [spritebatch\_invalidate](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_65f09563ddaca1b9)
- [spritebatch\_prefetch](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_30fa220f414eded9)
- [spritebatch\_push](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_91dda54fc45d72ef)
- [spritebatch\_reset\_function\_ptrs](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_a4cd6d1af5ae1d8f)
- [spritebatch\_set\_default\_config](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_ae053d8d071335f5)
- [spritebatch\_term](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_5465e17ef7c86d30)
- [spritebatch\_tick](../read.html?doc=html/operators/image-sprite.ru.md&lang=ru#reading-method-capi_14dc1957bc8d46f2)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Sprite (computer graphics) — перевод [двумерное растровое изображение, включённое в более крупную сцену…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

<a id="reading-source-2"></a>

2. Sprite (computer graphics) — перевод [разные устройства поддерживают разное число спрайтов…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

<a id="reading-source-3"></a>

3. stb\_rect\_pack — перевод [Подходит, например, для упаковки rectangular textures в atlas…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).

<a id="reading-source-4"></a>

4. Godot Engine — Sprite2D — перевод [Node, показывающий…](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html#:~:text=A%20node%20that%20displays%20a%202D%20texture).

<a id="reading-source-5"></a>

5. Godot — AtlasTexture — перевод [Область для…](https://docs.godotengine.org/en/stable/classes/class_atlastexture.html#:~:text=The%20region%20used%20to%20draw%20the%20atlas.).

<details>
<summary>Связанные материалы (6)</summary>

- [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io)
- [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array)
- [DevDocs: Структуры: представление данных в C](https://devdocs.io/c/language/struct)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Репозиторий: cute\_aseprite / Репозиторий: cute\_spritebatch](https://github.com/RandyGaul/cute_headers)
- [Википедия: Спрайт (компьютерная графика)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BF%D1%80%D0%B0%D0%B9%D1%82_%28%D0%BA%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0%29)

</details>


Wikipedia contributors: [Sprite (computer graphics) — авторы и история изменений](https://en.wikipedia.org/wiki/Sprite_(computer_graphics)?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Sean Barrett: [stb\_rect\_pack](https://github.com/nothings/stb/blob/master/stb_rect_pack.h). [Public domain](https://github.com/nothings/stb/blob/master/LICENSE).

Godot Engine contributors: [Godot Engine — Sprite2D](https://docs.godotengine.org/en/stable/classes/class_sprite2d.html).

Godot Engine contributors: [Godot — AtlasTexture](https://docs.godotengine.org/en/stable/classes/class_atlastexture.html). [Условия источника](https://docs.godotengine.org/en/stable/about/complying_with_licenses.html).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
