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

**Back to Reading for the Curious:** [Sound, signals and transmission / Digital audio](../read.html?doc=html/reading/index.en.md&lang=en#reading-signals-audio) · [How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-connection-music-synthesis) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-music-synthesis) · [How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en#reading-connection-music-synthesis) · [How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en#reading-connection-music-synthesis)

<a id="reading-content"></a>

# How MIDI messages and sound banks turn into audible music

A pressed key can trigger a piano, flute or imaginary instrument. MIDI, the Musical Instrument Digital Interface, communicates musical instructions: which note to start and when to release it. The sound wave is generated separately. One event sequence is therefore like a score that different instruments can perform.

## An event is not a waveform

Note On announces a note’s start; Note Off announces its release. A key number selects the note, while velocity communicates the intensity of the key action; its effect on loudness and timbre depends on the instrument. Pitch is perceived note height, and timing is an event’s moment. A MIDI channel routes events to a part or recipient; it is not the left or right channel of a finished audio recording. Simultaneous sounds exist as voices: separate active parts later mixed into the combined sound.

A protocol, an agreed set of message rules, lets devices interpret the instructions consistently. A digital interface defines how devices exchange data. Connectors provide the physical connection. A message has binary form, a bit representation, but is not a recorded waveform. Producing audible output requires a performer to turn events into audio samples, numerical values of the sound signal.

<a id="reading-figure-1"></a>

![From event to sound](images/music-synthesis-1.en.svg)

Musical events control an instrument; an audible waveform appears after voices are generated and mixed.

<a id="reading-quote-1"></a>

What is MIDI used for?

> for playing, editing, and recording music

[for playing, editing, and recording music…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).

A keyboard control can report its position and the time it changed. This [event record](../read.html?doc=html/reading/events-async.en.md&lang=en#reading-content) lets an editor shift the change in time without editing individual waveform samples.


<a id="reading-quote-4"></a>

> MIDI is a music description language in digital (binary) form.

[MIDI…](https://midi.org/about-midi-part-3midi-messages#:~:text=MIDI%20is%20a%20music%20description%20language%20in%20digital%20%28binary%29%20form).


## A timbre has several ingredients

A synthesizer generates sound by calculating a waveform or playing stored samples. A SoundFont is a bank of recorded sounds and rules linking them to note ranges and settings. A controller, a musical-control device, sends events; a sound module, a sound-generating device, chooses the resulting sound.

Each voice keeps its own sound state. An envelope defines its level over time: onset, sustain and decay. Voices are mixed into a buffer, a memory region holding a shared portion of samples. A MIDI event describes a performance action. The instrument determines the resulting sound.

<a id="reading-connection-digital-audio"></a>

Once voices, individual sounds, are selected, synthesis produces [audio samples](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-content). Storage and playback then follow the same rules as microphone-recorded audio.

<a id="reading-connection-differential-equations"></a>

One route to a timbre is an [ODE, an equation governing state change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-content), that models vibration. Time steps connect physical behaviour with generated sound.

<a id="reading-connection-filters"></a>

A [filter](../read.html?doc=html/reading/filters.en.md&lang=en#reading-content) can alter a generated sound’s frequency components, while an envelope controls its level over time. These distinct operations can jointly shape timbre.

<a id="reading-figure-2"></a>

![The level of one note](images/music-synthesis-2.en.svg)

An envelope shows the note’s level over time, not its underlying oscillation frequency.

<a id="reading-quote-2"></a>

Performance gestures become events; a separate sound-producing device interprets them.

> specifies musical instructions, such as a note's pitch, timing and velocity

[specifies musical instructions, such as a note's pitch…](https://en.wikipedia.org/w/index.php?title=MIDI&oldid=1387916894#mw-content-text).

Two players can strike the same key at different speeds. During playback an instrument can respond by selecting a different sample for the sharper strike.


## Music needs accurate timing

An audio block, a portion of samples processed together, usually contains several time instants. A scheduler places events at their intended moments. Deferring everything to the next block boundary may start notes late. The generator therefore handles an event within the block or divides processing at its time.

In the MIDI fixture, the prepared example file, key sixty receives Note On with velocity one hundred and Note Off five hundred milliseconds later. These events describe onset and release, not a completed sound lasting exactly half a second. The timing illustration shows the note-control interval; it simplifies away the release tail. That tail depends on the instrument’s envelope.

<a id="reading-connection-events-async"></a>

[Event loops](../read.html?doc=html/reading/events-async.en.md&lang=en#reading-content) and queues separate ready work from execution time. Timing is especially audible in MIDI: moving an event to a block boundary changes rhythm.

<a id="reading-figure-3"></a>

![Events belong inside an audio block](images/music-synthesis-3.en.svg)

Note On and Note Off fall between the boundaries of one audio block. The voice is active only over the corresponding interval; the scheduler preserves those internal times instead of shifting every event to the next block's start.

<a id="reading-example-music-synthesis-lmx-1"></a>

### Note-on and note-off have timestamps

SystemsFixtures provides MIDI containing one note. Its onset and release events are read first.

```lmx
first :@audio.TinySoundFont\tml_message audio.TinySoundFont\tml_load_memory(@(SystemsFixtures\midi[0]) length(SystemsFixtures\midi))
Standard\assert(first != 0 && first\type = TinySoundFontNative.TML_NOTE_ON() && first\time = 0)
Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative.TML_NOTE_OFF() && first\next\time = 500)
Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
```

Key sixty starts at zero and is released at 500 ms. No waveform is stored here; the selected instrument determines the release tail.

Full example: [more\_systems\_midi\_note\_duration.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=en#line-9).

<a id="reading-figure-4"></a>

![Note-on and note-off have timestamps](images/music-synthesis-4.en.svg)

Key 60 has events at zero and 500 ms; no waveform is stored here.

## The score is separate from the instrument

The first example exposes events; the second counts sequence properties: one MIDI channel, one note and five hundred milliseconds between its boundaries. The score, the event-based performance description, remains compact. It contains no samples from the selected instrument. Changing SoundFont can therefore transform the timbre without changing the sequence.

TinySoundFont in the next quotation performs the software-synthesizer role using SoundFont2 banks. A preset is a ready-made instrument setting within a bank, selecting sounds and parameters. Reading MIDI alone does not produce audio: choose a preset, route events to it and ask the synth to prepare samples.

<a id="reading-quote-3"></a>

> TinySoundFont is a software synthesizer using SoundFont2 sound bank files.

[TinySoundFont is a software synthesizer using SoundFont2 sound…](https://github.com/schellingb/TinySoundFont#overview).


<a id="reading-example-music-synthesis-lmx-2"></a>

### Count events and duration

first points to a loaded MIDI list, an event sequence. Counters and time variables are already declared to inspect its properties.

```lmx
Standard\assert(audio.TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
audio.TinySoundFont\tml_free(first)
```

The checks concern events. The list has one channel and one note, starting at time 0 with a duration of 500 milliseconds. That interval at 48,000 [frames per second](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-content) would occupy 24,000 frames. To obtain that count we had to choose a sample rate separately.

Full example: [more\_systems\_midi\_note\_duration.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=en#line-21).

<a id="reading-figure-5"></a>

![Count events and duration](images/music-synthesis-5.en.svg)

One channel, one note and 500 ms describe the score, not audio samples.

## Note-off need not mean instant silence

Release, the envelope’s decay after Note Off, explains why releasing a key need not silence the sound immediately. A voice remains active for as long as the instrument needs its sound. Stopping playback must account for these voices and sustain, notes held by a pedal or corresponding event.

The last fragment selects mono, one output channel, and a sample rate of 44,100 samples per second. An audio frame contains all channels’ samples for one instant; in mono that is one value. Half a second requires 22,050 frames. Rendering, computing those samples, must respect event times; buffer size alone does not specify note duration. The loaded bank and its lifetime, the period of valid use, remain the calling program’s responsibility.

<a id="reading-example-music-synthesis-lmx-3"></a>

### A SoundFont turns a note into PCM

font is a loaded tsf with preset zero available. Mono output at 44,100 Hz has already been selected; the fragment generates sound in that configuration.

```lmx
audio.tsf_note_on(font 0 60 1.0)
samples :[22050]short
audio.tsf_render_short(font @samples[0] 22050 0)
```

22,050 mono frames store half a second; the caller owns the font lifecycle.

<a id="reading-figure-6"></a>

![A SoundFont turns a note into PCM](images/music-synthesis-6.en.svg)

22,050 mono frames store half a second; the caller owns the font lifecycle.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Sound, signals and transmission / Digital audio](../read.html?doc=html/reading/index.en.md&lang=en#reading-signals-audio) · [How sound becomes samples, channels and buffers](../read.html?doc=html/reading/digital-audio.en.md&lang=en#reading-connection-music-synthesis) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-music-synthesis) · [How event loops keep programs responsive while operations wait](../read.html?doc=html/reading/events-async.en.md&lang=en#reading-connection-music-synthesis) · [How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en#reading-connection-music-synthesis)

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

<a id="reading-source-4"></a>

4. MIDI Association — MIDI Messages — [MIDI…](https://midi.org/about-midi-part-3midi-messages#:~:text=MIDI%20is%20a%20music%20description%20language%20in%20digital%20%28binary%29%20form).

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

The MIDI Association: [MIDI Association — MIDI Messages](https://midi.org/about-midi-part-3midi-messages).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
