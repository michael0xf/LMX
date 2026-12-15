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

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-connection-sprites) · [Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru#reading-connection-sprites)

<a id="reading-content"></a>

# Как sprites образуют движущуюся сцену и рисуются через batching

Sprite — небольшое изображение, включаемое в сцену как отдельный элемент. Игрового персонажа можно каждый кадр рисовать в новом месте; множество таких повторно используемых элементов образует движущийся мир.

## Один набор рисунков — много движений

Анимация переключает изображения по времени: шаг, следующий шаг, возвращение к началу цикла. Длительность кадров может различаться. Опорная точка задаёт, где изображение крепится к положению персонажа, поэтому смена картинки не должна случайно сдвигать ноги или голову. Прозрачные поля вокруг рисунка тоже влияют на размещение и размер используемой области. Несколько кадров часто хранят на одном большом изображении — texture atlas, где у каждого кадра свой прямоугольник.

<a id="reading-figure-2"></a>

![Движение по времени](images/sprites-2.ru.svg)

Изображение и положение обновляются согласованно перед рисованием сцены.

<a id="reading-quote-1"></a>

> В computer graphics sprite — двумерный bitmap, включаемый в более крупную сцену, чаще всего в 2D video game. Изначально словом sprite обозначались объекты фиксированного размера, которые аппаратно объединялись друг с другом и с фоном. Позднее термин стал использоваться шире.

перевод [В computer graphics sprite — двумерный bitmap, включаемый…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).


## Texture atlas собирает картинки вместе

Sprite хранит ссылку на нужный прямоугольник texture atlas. Это облегчает совместное использование текстуры. Между областями часто оставляют поля: при фильтрации соседние цвета не должны случайно попадать на край персонажа. Схема texture atlas показывает хранение, а не расположение объектов в игровом мире.

<a id="reading-connection-graphics-pipeline"></a>

Выбор frame лишь подготавливает данные: положение и вид sprite ещё проходят через [rendering pipeline](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru#reading-content).

<a id="reading-figure-1"></a>

![Кадры в texture atlas](images/sprites-1.ru.svg)

Отдельные области изображения содержат кадры, на которые ссылаются sprites.

<a id="reading-quote-2"></a>

> Аппаратные системы различаются поддерживаемым числом sprites, размером и цветами каждого sprite, а также специальными возможностями, например масштабированием или определением перекрытия с точностью до pixel.

перевод [Аппаратные системы различаются поддерживаемым числом sprites, размером и…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).


## Партия не отменяет порядок

Batching объединяет совместимые sprites в меньшее число команд. При этом важно сохранить смысл слоёв: фон, персонаж и передний план. Для полупрозрачных изображений перестановка часто меняет итоговый цвет. Поэтому ускорение нужно проверять вместе с правилами наложения, выбором материалов и обновлением кадров анимации, а не только числом вызовов рисования.

<a id="reading-connection-tilemaps"></a>

[Tile map](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-content) удобно хранит повторяющееся окружение, а sprites — отдельно движущиеся объекты поверх него.

<a id="reading-figure-3"></a>

![Batching сохраняет смысл слоёв](images/sprites-3.ru.svg)

Слева дан порядок трёх слоёв, справа — их совместный результат: foreground закрывает нижнюю часть character, а background остаётся позади. Группируя draw commands, нельзя потерять этот смысл перекрытия.

<a id="reading-example-sprites-lmx-1"></a>

### Три instances, одна texture

Batch и callbacks настроены; sprite имеет image_id 7 и размер 2 × 2.

```lmx
i :int 0
while: i < 3
    image\sprite\cute_spritebatch\spritebatch_push(@batch sprite)
    i += 1
image\sprite\cute_spritebatch\spritebatch_flush(@batch)
Standard\assert(state\submitted = 3 && state\created = 1)
image\sprite\cute_spritebatch\spritebatch_term(@batch)
Standard\assert(state\freed = 1)
```

Counters подтверждают три submissions и одну созданную texture.

Пример и операции: [more\_systems\_spritebatch\_reuse.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spritebatch_reuse.lm3&lang=ru#line-20) · [image\\sprite\\cute\_spritebatch\\spritebatch\_push](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73582) · [image\\sprite\\cute\_spritebatch\\spritebatch\_flush](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73617) · [image\\sprite\\cute\_spritebatch\\spritebatch\_term](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73634).

<a id="reading-figure-4"></a>

![Три instances, одна texture](images/sprites-4.ru.svg)

Counters подтверждают три submissions и одну созданную texture.

## Одна texture может появляться много раз

В spritebatch-примере три sprites имеют один image_id. Библиотеке нужны три размещения, но изображение можно загрузить в texture один раз. Instance — отдельное появление общей картинки со своими параметрами. Такое разделение особенно заметно у дождя, звёзд или повторяющихся tiles: число объектов на экране и число хранимых изображений растут по-разному.

<a id="reading-quote-3"></a>

> Подходит, например, для упаковки rectangular textures в atlas. Поворот не выполняется.

перевод [Подходит, например, для упаковки rectangular textures в atlas…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).


<a id="reading-example-sprites-lmx-2"></a>

### Четыре rectangles в atlas

items содержат два rectangles 4 × 4 и два 8 × 2; nodes выделены.

```lmx
image\stbrp_init_target(@context 8 8 @nodes[0] 8)
if: image\stbrp_pack_rects(@context @items[0] 4) != 1
    return: 1
```

Рисунок показывает допустимую упаковку, а не обещанный порядок API.

Пример и операции: [stb-pack-atlas.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fstb-pack-atlas.lm3&lang=ru#line-19) · [image\\stbrp\_init\_target](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75496) · [image\\stbrp\_pack\_rects](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-75511).

<a id="reading-figure-5"></a>

![Четыре rectangles в atlas](images/sprites-5.ru.svg)

Рисунок показывает допустимую упаковку, а не обещанный порядок API.

## Atlas экономит переключения, а не длительность кадров

Atlas packing размещает rectangles изображений внутри общей texture. Поворот, padding — промежуток между картинками — и допустимый размер относятся к упаковке. Время animation хранится отдельно: Aseprite-пример содержит один frame длительностью 100 ms. При нескольких frames animation должна читать их длительности, а не считать, что каждый вызов draw означает одинаковый шаг времени.

<a id="reading-example-sprites-lmx-3"></a>

### Frame хранит собственное время

SystemsFixtures содержит маленький Aseprite fixture.

```lmx
sprite :@image\sprite\cute_aseprite\ase_t image\sprite\cute_aseprite\cute_aseprite_load_from_memory(@(SystemsFixtures\aseprite[0]) length(SystemsFixtures\aseprite) 0)
Standard\assert(sprite != 0 && sprite\w = 1 && sprite\h = 1)
Standard\assert(sprite\frame_count = 1 && sprite\layer_count = 1)
Standard\assert(sprite\frames[0]\duration_milliseconds = 100)
Standard\assert(sprite\frames[0]\pixels[0]\r = 23 && sprite\frames[0]\pixels[0]\g = 67)
Standard\assert(sprite\frames[0]\pixels[0]\b = 101 && sprite\frames[0]\pixels[0]\a = 255)
image\sprite\cute_aseprite\cute_aseprite_free(sprite)
```

Один frame длится 100 ms и содержит pixel RGBA (23,67,101,255).

Пример и операции: [more\_systems\_aseprite\_pixel.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_aseprite_pixel.lm3&lang=ru#line-8) · [image\\sprite\\cute\_aseprite\\cute\_aseprite\_load\_from\_memory](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73425) · [image\\sprite\\cute\_aseprite\\cute\_aseprite\_free](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=ru#line-73434).

<a id="reading-figure-6"></a>

![Frame хранит собственное время](images/sprites-6.ru.svg)

Один frame длится 100 ms и содержит pixel RGBA (23,67,101,255).

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Изображения, интерфейсы и игры / Геометрия и игровые миры](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-graphics-worlds) · [Как tile map строит игровой мир из cells, layers и объектов](../read.html?doc=html/reading/tilemaps.ru.md&lang=ru#reading-connection-sprites) · [Как graphics pipeline превращает geometry сцены в изображение](../read.html?doc=html/reading/graphics-pipeline.ru.md&lang=ru#reading-connection-sprites)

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

1. Sprite (computer graphics) — перевод [В computer graphics sprite — двумерный bitmap, включаемый…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

<a id="reading-source-2"></a>

2. Sprite (computer graphics) — перевод [Аппаратные системы различаются поддерживаемым числом sprites, размером и…](https://en.wikipedia.org/w/index.php?title=Sprite_(computer_graphics)&oldid=1355854187#mw-content-text).

<a id="reading-source-3"></a>

3. stb\_rect\_pack — перевод [Подходит, например, для упаковки rectangular textures в atlas…](https://github.com/nothings/stb/blob/master/stb_rect_pack.h#L1-L13).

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

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
