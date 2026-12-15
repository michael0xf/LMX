<details>
<summary>Связанные материалы (6)</summary>

- [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io)
- [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont)
- [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)
- [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Звук, сигналы и передача / Цифровой звук](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-signals-audio) · [Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru#reading-connection-music-synthesis)

<a id="reading-content"></a>

# Как MIDI events и sound banks превращаются в музыку

MIDI — набор правил передачи музыкальных событий. Сообщение о нажатой клавише похоже на указание исполнителю: какую ноту начать, когда и с какой силой, а звук создаётся отдельно.

## Событие ещё не является звуком

Note On и Note Off управляют началом и окончанием нот. Другие MIDI messages меняют настройки инструмента и выразительные параметры. Одни и те же события могут звучать по-разному на разных инструментах. Чтобы воспроизвести запись, нужны и последовательность событий, и устройство или программа, которая превратит их в audio samples. Одновременно звучащие части создают отдельные voices — независимые генераторы звука, которые затем смешиваются.

<a id="reading-figure-1"></a>

![От события к звучанию](images/music-synthesis-1.ru.svg)

Музыкальные события управляют инструментом; слышимая волна появляется после генерации и смешивания voices.

<a id="reading-quote-1"></a>

> Musical Instrument Digital Interface (MIDI) — технический стандарт, описывающий communication protocol, digital interface и электрические connectors, соединяющие множество электронных музыкальных инструментов, компьютеров и связанных audio devices для исполнения, редактирования и записи музыки. Один MIDI cable может передавать до шестнадцати channels MIDI data, каждый из которых можно направить отдельному устройству.

перевод [Musical Instrument Digital Interface (MIDI) — технический стандарт…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).


## Тембр складывается из нескольких частей

Synthesizer — генератор звучания — может вычислять волну или воспроизводить сохранённые samples. SoundFont связывает такие samples с диапазонами нот и параметрами звучания. Envelope описывает изменение уровня во времени: например, быстрое начало и постепенное затухание. Полученные voices смешиваются в общий звуковой buffer.

<a id="reading-connection-digital-audio"></a>

После выбора инструмента и голосов synthesis создаёт [audio samples](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru#reading-content), которые передаются на воспроизведение.

<a id="reading-figure-2"></a>

![Уровень одной ноты](images/music-synthesis-2.ru.svg)

Envelope показывает изменение уровня ноты во времени, а не частоту колебаний внутри звука.

<a id="reading-quote-2"></a>

> Каждое взаимодействие с клавишей, кнопкой, ручкой или ползунком превращается в MIDI event с музыкальными указаниями, например pitch, timing и velocity ноты. Частое применение MIDI — игра на MIDI keyboard или другом controller, который запускает digital sound module с синтезированными звуками; слушатель слышит их через keyboard amplifier.

перевод [Каждое взаимодействие с клавишей, кнопкой, ручкой или ползунком…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).


## Музыке нужна точность времени

Scheduler должен помещать события в правильные моменты внутри audio blocks. Если откладывать всё до начала следующего блока, ритм может стать неточным. При остановке воспроизведения нужно завершить активные voices и обработать удержание нот. Число voices и объём набора samples влияют на потребление памяти и работу генератора в реальном времени.

<a id="reading-figure-3"></a>

![События попадают внутрь audio block](images/music-synthesis-3.ru.svg)

Note On и Note Off отмечены между границами одного audio block. Voice активен только на соответствующем интервале; scheduler сохраняет эти внутренние моменты, вместо того чтобы переносить все события к началу следующего блока.

<a id="reading-example-music-synthesis-lmx-1"></a>

### Note-on и note-off разделены временем

SystemsFixtures содержит MIDI с одной нотой.

```lmx
first :@audio\TinySoundFont\tml_message audio\TinySoundFont\tml_load_memory(@(SystemsFixtures\midi[0]) length(SystemsFixtures\midi))
Standard\assert(first != 0 && first\type = TinySoundFontNative\TML_NOTE_ON() && first\time = 0)
Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative\TML_NOTE_OFF() && first\next\time = 500)
Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
```

Key 60 звучит по событиям от 0 до 500 ms; waveform здесь отсутствует.

Пример и операции: [more\_systems\_midi\_note\_duration.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=ru#line-9) · [audio\\TinySoundFont\\tml\_load\_memory](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-127).

<a id="reading-figure-4"></a>

![Note-on и note-off разделены временем](images/music-synthesis-4.ru.svg)

Key 60 звучит по событиям от 0 до 500 ms; waveform здесь отсутствует.

## Партитура отделена от инструмента

В MIDI-примере key 60 включается с velocity 100 и выключается через 500 ms. Эти события сообщают, что и когда сыграть, но не содержат записанной волны. SoundFont — банк sampled instruments и правил их воспроизведения — добавляет тембр. Один поток MIDI можно исполнить разными банками; при этом моменты событий останутся теми же, а waveform изменится.

<a id="reading-quote-3"></a>

> TinySoundFont — software synthesizer, использующий банки SoundFont2.

перевод [TinySoundFont — software synthesizer, использующий банки SoundFont2…](https://github.com/schellingb/TinySoundFont#overview).


<a id="reading-example-music-synthesis-lmx-2"></a>

### Посчитать события и длительность

first — загруженный MIDI list; counters и output times объявлены.

```lmx
Standard\assert(audio\TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
audio\TinySoundFont\tml_free(first)
```

Один channel, одна нота и 500 ms описывают score, а не audio samples.

Пример и операции: [more\_systems\_midi\_note\_duration.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=ru#line-21) · [audio\\TinySoundFont\\tml\_get\_info](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-199) · [audio\\TinySoundFont\\tml\_free](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-652).

<a id="reading-figure-5"></a>

![Посчитать события и длительность](images/music-synthesis-5.ru.svg)

Один channel, одна нота и 500 ms описывают score, а не audio samples.

## Note-off и окончание звука — разные моменты

Envelope — изменение громкости во времени — может включать release, постепенное затухание после note-off. Synthesizer поэтому хранит активные voices, отдельные звучания, даже когда событие отпускания уже получено. При sample rate 44 100 полсекунды mono output занимают 22 050 frames. Render следует согласовать с event timing; размер очередного buffer сам по себе не определяет длительность музыкальной ноты.

<a id="reading-example-music-synthesis-lmx-3"></a>

### SoundFont превращает note в PCM

font — уже загруженный tsf; выбран mono output 44 100 Hz; preset 0 существует.

```lmx
audio\tsf_note_on(font 0 60 1.0)
samples :[22050]short
audio\tsf_render_short(font @samples[0] 22050 0)
```

Buffer в 22 050 frames хранит полсекунды mono; full font lifecycle остаётся у caller.

Пример и операции: [audio.lm2](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-486) · [audio\\tsf\_render\_short](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=ru#line-597).

<a id="reading-figure-6"></a>

![SoundFont превращает note в PCM](images/music-synthesis-6.ru.svg)

Buffer в 22 050 frames хранит полсекунды mono; full font lifecycle остаётся у caller.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Звук, сигналы и передача / Цифровой звук](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-signals-audio) · [Как digital audio превращает звук в samples, channels и buffers](../read.html?doc=html/reading/digital-audio.ru.md&lang=ru#reading-connection-music-synthesis)

<details>
<summary>К разделам полной справки (56)</summary>

**media:TinySoundFont — справка по методам**

- [tml\_free](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_5afbbd2e0744d75a)
- [tml\_get\_info](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_4ad8a8d6d2152512)
- [tml\_get\_tempo\_value](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_7a84557756d9192b)
- [tml\_load](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_ddc63b9a40b06947)
- [tml\_load\_filename](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_c493c7a42dd2b68f)
- [tml\_load\_memory](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_8f224458342e90f4)
- [tml\_load\_tsf\_stream](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_89daeabab65789da)
- [tsf\_active\_voice\_count](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_f2e9ece13cafbdf3)
- [tsf\_bank\_get\_presetname](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_85175a4c92ab2315)
- [tsf\_bank\_note\_off](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_ffac70403c7a305e)
- [tsf\_bank\_note\_on](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_ca5d802ff3da1cf9)
- [tsf\_close](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_25392c31f14654c5)
- [tsf\_copy](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_df9a966c4510b295)
- [tsf\_get\_presetcount](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_1c8aa7870cef8a56)
- [tsf\_get\_presetindex](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_486b056f147d2cf9)
- [tsf\_get\_presetname](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_8a4eb5f102dd917f)
- [tsf\_load](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_2d1cec361388f64c)
- [tsf\_load\_filename](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_eff01f1da4cf7ae6)
- [tsf\_load\_memory](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_bc1551804c844b00)
- [tsf\_note\_off](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_e7488aa46dd5910f)
- [tsf\_note\_off\_all](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_7b29f6374cd9f265)
- [tsf\_note\_on](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_ed4d04c2447d0540)
- [tsf\_render\_float](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_eb73428d6a125c45)
- [tsf\_render\_short](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_35a64b7fc0b0dff8)
- [tsf\_reset](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_67ce18d22980401c)
- [tsf\_set\_max\_voices](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_bcd2e06d1ba68838)
- [tsf\_set\_output](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_7119b990a0e5d12c)
- [tsf\_set\_volume](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.ru.md&lang=ru#method-capi_0427211921e9adb4)

**Синтез и музыкальные инструменты**

- [tml\_free](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_5afbbd2e0744d75a)
- [tml\_get\_info](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_4ad8a8d6d2152512)
- [tml\_get\_tempo\_value](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_7a84557756d9192b)
- [tml\_load](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_ddc63b9a40b06947)
- [tml\_load\_filename](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_c493c7a42dd2b68f)
- [tml\_load\_memory](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_8f224458342e90f4)
- [tml\_load\_tsf\_stream](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_89daeabab65789da)
- [tsf\_active\_voice\_count](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_f2e9ece13cafbdf3)
- [tsf\_bank\_get\_presetname](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_85175a4c92ab2315)
- [tsf\_bank\_note\_off](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_ffac70403c7a305e)
- [tsf\_bank\_note\_on](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_ca5d802ff3da1cf9)
- [tsf\_close](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_25392c31f14654c5)
- [tsf\_copy](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_df9a966c4510b295)
- [tsf\_get\_presetcount](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_1c8aa7870cef8a56)
- [tsf\_get\_presetindex](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_486b056f147d2cf9)
- [tsf\_get\_presetname](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_8a4eb5f102dd917f)
- [tsf\_load](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_2d1cec361388f64c)
- [tsf\_load\_filename](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_eff01f1da4cf7ae6)
- [tsf\_load\_memory](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_bc1551804c844b00)
- [tsf\_note\_off](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_e7488aa46dd5910f)
- [tsf\_note\_off\_all](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_7b29f6374cd9f265)
- [tsf\_note\_on](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_ed4d04c2447d0540)
- [tsf\_render\_float](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_eb73428d6a125c45)
- [tsf\_render\_short](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_35a64b7fc0b0dff8)
- [tsf\_reset](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_67ce18d22980401c)
- [tsf\_set\_max\_voices](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_bcd2e06d1ba68838)
- [tsf\_set\_output](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_7119b990a0e5d12c)
- [tsf\_set\_volume](../read.html?doc=html/operators/audio--synthesis.ru.md&lang=ru#reading-method-capi_0427211921e9adb4)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. MIDI — перевод [Musical Instrument Digital Interface (MIDI) — технический стандарт…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).

<a id="reading-source-2"></a>

2. MIDI — перевод [Каждое взаимодействие с клавишей, кнопкой, ручкой или ползунком…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).

<a id="reading-source-3"></a>

3. TinySoundFont: overview — перевод [TinySoundFont — software synthesizer, использующий банки SoundFont2…](https://github.com/schellingb/TinySoundFont#overview).

<details>
<summary>Связанные материалы (6)</summary>

- [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io)
- [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types)
- [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free)
- [Википедия: SoundFont (англ.)](https://en.wikipedia.org/wiki/SoundFont)
- [Репозиторий: TinySoundFont](https://github.com/schellingb/TinySoundFont)
- [Википедия: MIDI](https://ru.wikipedia.org/wiki/MIDI)

</details>


Wikipedia contributors: [MIDI — авторы и история изменений](https://en.wikipedia.org/wiki/MIDI?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Bernhard Schelling: [TinySoundFont: overview](https://github.com/schellingb/TinySoundFont). [Условия источника](https://github.com/schellingb/TinySoundFont/blob/main/LICENSE).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
