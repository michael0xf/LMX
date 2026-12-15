<details>
<summary>Related materials (6)</summary>

- [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io)
- [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI)
- [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont)
- [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Sound, signals and transmission / Digital audio](../read.html?doc=html/reading/index.en.md&lang=en#reading-signals-audio) · [How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-connection-music-synthesis)

<a id="reading-content"></a>

# How MIDI messages and sound banks turn into audible music

MIDI specifies musical events. A key-press message resembles an instruction to a performer: which note to start, when and how strongly. Sound generation happens separately.

## An event is not a waveform

Note On and Note Off control note starts and ends. Other MIDI messages change instrument settings and expressive parameters. The same events can sound different on different instruments. Playback therefore needs both the event sequence and a device or program that turns it into audio samples. Simultaneously sounding parts use separate voices, independent sound generators whose outputs are then mixed.

<a id="reading-figure-1"></a>

![From event to sound](images/music-synthesis-1.en.svg)

Musical events control an instrument; an audible waveform appears after voices are generated and mixed.

<a id="reading-quote-1"></a>

MIDI standardizes exchanges between musical devices rather than prescribing one instrument sound.

> for playing, editing, and recording music

[for playing, editing, and recording music…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).


## A timbre has several ingredients

A synthesizer may calculate a waveform or play stored samples. SoundFont associates samples with note ranges and sound parameters. An envelope describes level over time, such as a sharp onset followed by decay. The resulting voices are mixed into a common audio buffer.

<a id="reading-connection-digital-audio"></a>

After instruments and voices are chosen, synthesis produces [audio samples](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-content) for playback.

<a id="reading-figure-2"></a>

![The level of one note](images/music-synthesis-2.en.svg)

An envelope shows the note’s level over time, not its underlying oscillation frequency.

<a id="reading-quote-2"></a>

Performance gestures become events; a separate sound-producing device interprets them.

> specifies musical instructions, such as a note's pitch, timing and velocity

[specifies musical instructions, such as a note's pitch…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).


## Music needs accurate timing

A scheduler places events at the correct instants within audio blocks. Deferring every event to the next block boundary can disturb timing. Stopping playback must handle active voices and sustained notes. Voice count and sample-bank size affect memory use and whether synthesis can keep up with real-time playback.

<a id="reading-figure-3"></a>

![Events belong inside an audio block](images/music-synthesis-3.en.svg)

Note On and Note Off fall between the boundaries of one audio block. The voice is active only over the corresponding interval; the scheduler preserves those internal times instead of shifting every event to the next block's start.

<a id="reading-example-music-synthesis-lmx-1"></a>

### Note-on and note-off have timestamps

SystemsFixtures contains MIDI with one note.

```lmx
first :@audio\TinySoundFont\tml_message audio\TinySoundFont\tml_load_memory(@(SystemsFixtures\midi[0]) length(SystemsFixtures\midi))
Standard\assert(first != 0 && first\type = TinySoundFontNative\TML_NOTE_ON() && first\time = 0)
Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative\TML_NOTE_OFF() && first\next\time = 500)
Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
```

Key 60 has events at zero and 500 ms; no waveform is stored here.

Example and operations: [more\_systems\_midi\_note\_duration.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=en#line-9) · [audio\\TinySoundFont\\tml\_load\_memory](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-127).

<a id="reading-figure-4"></a>

![Note-on and note-off have timestamps](images/music-synthesis-4.en.svg)

Key 60 has events at zero and 500 ms; no waveform is stored here.

## The score is separate from the instrument

The MIDI example turns key 60 on at velocity 100 and turns it off 500 ms later. These events specify what and when to play, not a recorded waveform. A SoundFont is a bank of sampled instruments and playback rules that supplies timbre. The same MIDI events can be played through different banks: event times remain the same while the waveform changes.

<a id="reading-quote-3"></a>

> TinySoundFont is a software synthesizer using SoundFont2 sound bank files.

[TinySoundFont is a software synthesizer using SoundFont2 sound…](https://github.com/schellingb/TinySoundFont#overview).


<a id="reading-example-music-synthesis-lmx-2"></a>

### Count events and duration

first is a loaded MIDI list; counters and output times are declared.

```lmx
Standard\assert(audio\TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
audio\TinySoundFont\tml_free(first)
```

One channel, one note and 500 ms describe the score, not audio samples.

Example and operations: [more\_systems\_midi\_note\_duration.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=en#line-21) · [audio\\TinySoundFont\\tml\_get\_info](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-199) · [audio\\TinySoundFont\\tml\_free](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-652).

<a id="reading-figure-5"></a>

![Count events and duration](images/music-synthesis-5.en.svg)

One channel, one note and 500 ms describe the score, not audio samples.

## Note-off need not mean instant silence

An envelope describes amplitude over time and may include a release stage after note-off. A synthesizer can therefore keep voices, individual sounding notes, active after receiving the release event. At 44,100 frames/s, half a second of mono output contains 22,050 frames. Rendering must follow event timing; a buffer’s size alone does not determine a note’s musical duration.

<a id="reading-example-music-synthesis-lmx-3"></a>

### A SoundFont turns a note into PCM

font is a loaded tsf configured for mono 44,100 Hz output; preset zero exists.

```lmx
audio\tsf_note_on(font 0 60 1.0)
samples :[22050]short
audio\tsf_render_short(font @samples[0] 22050 0)
```

22,050 mono frames store half a second; the caller owns the font lifecycle.

Example and operations: [audio.lm2](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-486) · [audio\\tsf\_render\_short](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-597).

<a id="reading-figure-6"></a>

![A SoundFont turns a note into PCM](images/music-synthesis-6.en.svg)

22,050 mono frames store half a second; the caller owns the font lifecycle.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Sound, signals and transmission / Digital audio](../read.html?doc=html/reading/index.en.md&lang=en#reading-signals-audio) · [How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-connection-music-synthesis)

<details>
<summary>Back to the full reference (56)</summary>

**media:TinySoundFont — method reference**

- [tml\_free](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_5afbbd2e0744d75a)
- [tml\_get\_info](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_4ad8a8d6d2152512)
- [tml\_get\_tempo\_value](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_7a84557756d9192b)
- [tml\_load](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_ddc63b9a40b06947)
- [tml\_load\_filename](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_c493c7a42dd2b68f)
- [tml\_load\_memory](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_8f224458342e90f4)
- [tml\_load\_tsf\_stream](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_89daeabab65789da)
- [tsf\_active\_voice\_count](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_f2e9ece13cafbdf3)
- [tsf\_bank\_get\_presetname](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_85175a4c92ab2315)
- [tsf\_bank\_note\_off](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_ffac70403c7a305e)
- [tsf\_bank\_note\_on](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_ca5d802ff3da1cf9)
- [tsf\_close](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_25392c31f14654c5)
- [tsf\_copy](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_df9a966c4510b295)
- [tsf\_get\_presetcount](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_1c8aa7870cef8a56)
- [tsf\_get\_presetindex](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_486b056f147d2cf9)
- [tsf\_get\_presetname](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_8a4eb5f102dd917f)
- [tsf\_load](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_2d1cec361388f64c)
- [tsf\_load\_filename](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_eff01f1da4cf7ae6)
- [tsf\_load\_memory](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_bc1551804c844b00)
- [tsf\_note\_off](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_e7488aa46dd5910f)
- [tsf\_note\_off\_all](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_7b29f6374cd9f265)
- [tsf\_note\_on](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_ed4d04c2447d0540)
- [tsf\_render\_float](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_eb73428d6a125c45)
- [tsf\_render\_short](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_35a64b7fc0b0dff8)
- [tsf\_reset](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_67ce18d22980401c)
- [tsf\_set\_max\_voices](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_bcd2e06d1ba68838)
- [tsf\_set\_output](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_7119b990a0e5d12c)
- [tsf\_set\_volume](../read.html?doc=docs/core_catalog/bindings/help/media_TinySoundFont.md&lang=en#method-capi_0427211921e9adb4)

**Synthesis and instruments**

- [tml\_free](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_5afbbd2e0744d75a)
- [tml\_get\_info](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_4ad8a8d6d2152512)
- [tml\_get\_tempo\_value](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_7a84557756d9192b)
- [tml\_load](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_ddc63b9a40b06947)
- [tml\_load\_filename](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_c493c7a42dd2b68f)
- [tml\_load\_memory](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_8f224458342e90f4)
- [tml\_load\_tsf\_stream](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_89daeabab65789da)
- [tsf\_active\_voice\_count](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_f2e9ece13cafbdf3)
- [tsf\_bank\_get\_presetname](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_85175a4c92ab2315)
- [tsf\_bank\_note\_off](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_ffac70403c7a305e)
- [tsf\_bank\_note\_on](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_ca5d802ff3da1cf9)
- [tsf\_close](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_25392c31f14654c5)
- [tsf\_copy](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_df9a966c4510b295)
- [tsf\_get\_presetcount](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_1c8aa7870cef8a56)
- [tsf\_get\_presetindex](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_486b056f147d2cf9)
- [tsf\_get\_presetname](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_8a4eb5f102dd917f)
- [tsf\_load](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_2d1cec361388f64c)
- [tsf\_load\_filename](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_eff01f1da4cf7ae6)
- [tsf\_load\_memory](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_bc1551804c844b00)
- [tsf\_note\_off](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_e7488aa46dd5910f)
- [tsf\_note\_off\_all](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_7b29f6374cd9f265)
- [tsf\_note\_on](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_ed4d04c2447d0540)
- [tsf\_render\_float](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_eb73428d6a125c45)
- [tsf\_render\_short](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_35a64b7fc0b0dff8)
- [tsf\_reset](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_67ce18d22980401c)
- [tsf\_set\_max\_voices](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_bcd2e06d1ba68838)
- [tsf\_set\_output](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_7119b990a0e5d12c)
- [tsf\_set\_volume](../read.html?doc=html/operators/audio--synthesis.en.md&lang=en#reading-method-capi_0427211921e9adb4)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. MIDI — [for playing, editing, and recording music…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).

<a id="reading-source-2"></a>

2. MIDI — [specifies musical instructions, such as a note's pitch…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).

<a id="reading-source-3"></a>

3. TinySoundFont: overview — [TinySoundFont is a software synthesizer using SoundFont2 sound…](https://github.com/schellingb/TinySoundFont#overview).

<details>
<summary>Related materials (6)</summary>

- [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io)
- [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types)
- [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free)
- [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI)
- [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont)
- [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

</details>


Wikipedia contributors: [MIDI — contributors and revision history](https://en.wikipedia.org/wiki/MIDI?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Bernhard Schelling: [TinySoundFont: overview](https://github.com/schellingb/TinySoundFont). [Source terms](https://github.com/schellingb/TinySoundFont/blob/main/LICENSE).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
