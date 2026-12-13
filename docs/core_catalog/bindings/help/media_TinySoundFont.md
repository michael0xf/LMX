# media:TinySoundFont — method reference

Pinned source version: `header v0.9; pinned commit`. License: MIT (TinySoundFont); Zlib (TinyMidiLoader, embedded in tml.h).

<a id="example"></a>
## LMX example · `tml_load_memory`

Playback needs a list of MIDI events. Ask TinyMidiLoader to read one from a buffer of 14 zero bytes.

```lm2
ReadMidiHeader:
    const: @: data
    return: @audio\TinySoundFont\TMLDEF_tml_message
    run:
        int: length := 14
        return: audio\TinySoundFont\tml_load_memory(data length)
```

The initial `MThd` marker is missing, so the loader returns a null pointer. There are no events to play.

[`tml_load_memory`](#method-capi_8f224458342e90f4)

## Practical examples

- [Read a note’s duration from MIDI](#scenario-more_systems_midi_note_duration)

## Function examples

[`tml_load_filename`](#worked-capi_c493c7a42dd2b68f) · [`tsf_get_presetcount`](#worked-capi_1c8aa7870cef8a56)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_5afbbd2e0744d75a"></a>
## `tml_free`

Free all the memory of the linked message list (can also call free() manually)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tml_message` | First message of the linked list of loaded MIDI events, with event timing and channel data. † |

**LMX result type:** `TMLDEF_void`.

```c
TMLDEF void tml_free ( tml_message * f )
```

**Native result:** `TMLDEF void`.

**Call shape [`tml_free`](../audio.lm2#L715):**

```lm2
audio\TinySoundFont\tml_free(input_f)
```

**Implementation in header:** [tml.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-522) · [LMX adapter: audio.lm2:709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-709)

Source: [tml.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-140) · [LMX adapter: audio.lm2:709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-709) · [tml.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-141) · [LMX adapter: audio.lm2:709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-709)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4ad8a8d6d2152512"></a>
## `tml_get_info`

Get infos about this loaded MIDI file, returns the note count NULL can be passed for any output value pointer if not needed. (i.e. 1 if channel 15 is used but no other)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `first_message` | `@tml_message` | First message of the linked list of loaded MIDI events, with event timing and channel data. † |
| `used_channels` | `@int` | Will be set to how many channels play notes |
| `used_programs` | `@int` | Will be set to how many different programs are used |
| `total_notes` | `@int` | Will be set to the total number of note on messages |
| `time_first_note` | `@uint` | Will be set to the time of the first note on message |
| `time_length` | `@uint` | Will be set to the total time in milliseconds |

**LMX result type:** `TMLDEF_int`.

```c
TMLDEF int tml_get_info ( tml_message * first_message , int * used_channels , int * used_programs , int * total_notes , unsigned int * time_first_note , unsigned int * time_length )
```

**Native result:** `TMLDEF int`.

**Call shape [`tml_get_info`](../audio.lm2#L262):**

```lm2
audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
```

**Implementation in header:** [tml.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-491) · [LMX adapter: audio.lm2:247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-247)

Source: [tml.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-127) · [LMX adapter: audio.lm2:247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-247) · [tml.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-135) · [LMX adapter: audio.lm2:247](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-247)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7a84557756d9192b"></a>
## `tml_get_tempo_value`

Read the tempo (microseconds per quarter note) value from a message with the type TML_SET_TEMPO

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `set_tempo_message` | `@tml_message` | MIDI tempo-change message whose tempo is read in microseconds per quarter note. † |

**LMX result type:** `TMLDEF_int`.

```c
TMLDEF int tml_get_tempo_value ( tml_message * set_tempo_message )
```

**Native result:** `TMLDEF int`.

**Call shape [`tml_get_tempo_value`](../audio.lm2#L726):**

```lm2
audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
```

**Implementation in header:** [tml.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-514) · [LMX adapter: audio.lm2:719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-719)

Source: [tml.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-137) · [LMX adapter: audio.lm2:719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-719) · [tml.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-138) · [LMX adapter: audio.lm2:719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-719)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ddc63b9a40b06947"></a>
## `tml_load`

Generic Midi loading method using the stream structure above

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@struct_tml_stream` | MIDI input stream containing a byte-read callback and its custom context. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load ( struct tml_stream * stream )
```

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load`](../audio.lm2#L682):**

```lm2
audio\TinySoundFont\tml_load(input_stream)
```

**Implementation in header:** [tml.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-384) · [LMX adapter: audio.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-676)

Source: [tml.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-153) · [LMX adapter: audio.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-676) · [tml.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-154) · [LMX adapter: audio.lm2:676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-676)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c493c7a42dd2b68f"></a>
## `tml_load_filename`

Directly load a MIDI file from a .mid file path

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_filename ( const char * filename )
```

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load_filename`](../audio.lm2#L119):**

```lm2
audio\TinySoundFont\tml_load_filename(input_filename)
```

<a id="worked-capi_c493c7a42dd2b68f"></a>
**LMX example · `tml_load_filename`**

Save the address returned by `tml_load_filename` and check it before accessing the data.

```lm2
@audio\TinySoundFont\TMLDEF_tml_message: address := audio\TinySoundFont\tml_load_filename(filename)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [tml.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-210) · [LMX adapter: audio.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-113)

Source: [tml.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-120) · [LMX adapter: audio.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-113) · [tml.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-121) · [LMX adapter: audio.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-113)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8f224458342e90f4"></a>
## `tml_load_memory`

Load a MIDI file from a block of memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | Memory containing an encoded MIDI file. † |
| `size` | `int` | Number of bytes available in the input file buffer. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_memory ( const void * buffer , int size )
```

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load_memory`](../audio.lm2#L190):**

```lm2
audio\TinySoundFont\tml_load_memory(input_buffer input_size)
```

**Implementation in header:** [tml.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-229) · [LMX adapter: audio.lm2:182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-182)

Source: [tml.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-124) · [LMX adapter: audio.lm2:182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-182) · [tml.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-125) · [LMX adapter: audio.lm2:182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-182)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)

<a id="scenario-more_systems_midi_note_duration"></a>
**Read a note’s duration from MIDI**

MIDI stores note events rather than a waveform. Load one C4 note: on at time zero, then off after 96 ticks at 96 ticks per quarter note.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/media_TinySoundFont.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsMidiNoteDuration:
    return: int
    run:
        @audio\TinySoundFont\tml_message: first := audio\TinySoundFont\tml_load_memory(@SystemsFixtures\midi[0] length(SystemsFixtures\midi))
        Standard\assert(first != 0 && first\type = TinySoundFontNative\TML_NOTE_ON() && first\time = 0)
        Standard\assert(first\data\bytes\first\key = 60 && first\data\bytes\second\velocity = 100)
        Standard\assert(first\next != 0 && first\next\type = TinySoundFontNative\TML_NOTE_OFF() && first\next\time = 500)
        Standard\assert(first\next\data\bytes\first\key = 60 && first\next\next = 0)
        int:
            channels := 0
            programs := 0
            notes := 0
        uint:
            start := 99
            duration := 0
        Standard\assert(audio\TinySoundFont\tml_get_info(first @channels @programs @notes @start @duration) = 1)
        Standard\assert(channels = 1 && notes = 1 && start = 0 && duration = 500)
        audio\TinySoundFont\tml_free(first)
        Standard\puts("MIDI: note 60 lasts 500 ms")
        return: 0
```

At the default tempo its duration is 500 ms. The list contains note-on and note-off events for note 60; release the original list as a whole.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_midi_note_duration.lm3&lang=en&ref=main#line-1)


<a id="method-capi_89daeabab65789da"></a>
## `tml_load_tsf_stream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@struct_tsf_stream` | Input stream with custom context and callbacks for reading bytes and skipping forward. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_tsf_stream ( struct tsf_stream * stream )
```

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load_tsf_stream`](../audio.lm2#L693):**

```lm2
audio\TinySoundFont\tml_load_tsf_stream(input_stream)
```

**Implementation in header:** [tml.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-486) · [LMX adapter: audio.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-687)

Source: [tml.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-158) · [LMX adapter: audio.lm2:687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-687)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_f2e9ece13cafbdf3"></a>
## `tsf_active_voice_count`

Returns the number of active voices

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_active_voice_count ( tsf * f )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_active_voice_count`](../audio.lm2#L737):**

```lm2
audio\TinySoundFont\tsf_active_voice_count(input_f)
```

**Implementation in header:** [tsf.h:1702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1702) · [LMX adapter: audio.lm2:731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-731)

Source: [tsf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-186) · [LMX adapter: audio.lm2:731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-731) · [tsf.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-187) · [LMX adapter: audio.lm2:731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-731)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_85175a4c92ab2315"></a>
## `tsf_bank_get_presetname`

Returns the name of a preset by bank and preset number

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `const: @tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |

**LMX result type:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_bank_get_presetname ( const tsf * f , int bank , int preset_number )
```

**Native result:** `TSFDEF const char *`.

**Call shape [`tsf_bank_get_presetname`](../audio.lm2#L242):**

```lm2
audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
```

**Implementation in header:** [tsf.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1523) · [LMX adapter: audio.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-233)

Source: [tsf.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-113) · [LMX adapter: audio.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-233) · [tsf.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-114) · [LMX adapter: audio.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-233)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ffac70403c7a305e"></a>
## `tsf_bank_note_off`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |
| `key` | `int` | MIDI note number from 0 to 127; 60 denotes middle C. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_bank_note_off ( tsf * f , int bank , int preset_number , int key )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_bank_note_off`](../audio.lm2#L563):**

```lm2
audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
```

**Implementation in header:** [tsf.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1687) · [LMX adapter: audio.lm2:554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-554)

Source: [tsf.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-181) · [LMX adapter: audio.lm2:554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-554)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ca5d802ff3da1cf9"></a>
## `tsf_bank_note_on`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |
| `key` | `int` | MIDI note number from 0 to 127; 60 denotes middle C. † |
| `vel` | `float` | Normalized note velocity from 0 to 1; zero requests note-off. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_bank_note_on ( tsf * f , int bank , int preset_number , int key , float vel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_bank_note_on`](../audio.lm2#L621):**

```lm2
audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
```

**Implementation in header:** [tsf.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1660) · [LMX adapter: audio.lm2:610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-610)

Source: [tsf.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-176) · [LMX adapter: audio.lm2:610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-610)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_b8797dd94873af92"></a>
## `tsf_channel_get_pan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_pan ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Call shape [`tsf_channel_get_pan`](../audio.lm2#L305):**

```lm2
audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
```

**Implementation in header:** [tsf.h:2050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2050) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

Source: [tsf.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-241) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_0b936e162d73bae2"></a>
## `tsf_channel_get_pitchrange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_pitchrange ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Call shape [`tsf_channel_get_pitchrange`](../audio.lm2#L311):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
```

**Implementation in header:** [tsf.h:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2065) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

Source: [tsf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-244) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7177723fd49006ad"></a>
## `tsf_channel_get_pitchwheel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_pitchwheel ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_get_pitchwheel`](../audio.lm2#L334):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
```

**Implementation in header:** [tsf.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2060) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

Source: [tsf.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-243) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c05fcbbcaabccced"></a>
## `tsf_channel_get_preset_bank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_bank ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_get_preset_bank`](../audio.lm2#L340):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
```

**Implementation in header:** [tsf.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2040) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

Source: [tsf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-239) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e497da609bd35e47"></a>
## `tsf_channel_get_preset_index`

Get current values set on the channels

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_index ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_get_preset_index`](../audio.lm2#L347):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
```

**Implementation in header:** [tsf.h:2035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2035) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

Source: [tsf.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-237) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327) · [tsf.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-238) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_054e2cf4591ee664"></a>
## `tsf_channel_get_preset_number`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_number ( tsf * f , int channel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_get_preset_number`](../audio.lm2#L353):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
```

**Implementation in header:** [tsf.h:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2045) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

Source: [tsf.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-240) · [LMX adapter: audio.lm2:327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_a22cdae3eeaf4418"></a>
## `tsf_channel_get_tuning`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_tuning ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Call shape [`tsf_channel_get_tuning`](../audio.lm2#L317):**

```lm2
audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
```

**Implementation in header:** [tsf.h:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2070) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

Source: [tsf.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-245) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4be8b14810c9ad54"></a>
## `tsf_channel_get_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_float`.

```c
TSFDEF float tsf_channel_get_volume ( tsf * f , int channel )
```

**Native result:** `TSFDEF float`.

**Call shape [`tsf_channel_get_volume`](../audio.lm2#L323):**

```lm2
audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
```

**Implementation in header:** [tsf.h:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2055) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

Source: [tsf.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-242) · [LMX adapter: audio.lm2:298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c6546233be2c9254"></a>
## `tsf_channel_midi_control`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `controller` | `int` | MIDI Control Change controller number, selecting the channel control to update. † |
| `control_value` | `int` | Value carried by the MIDI Control Change message for the selected controller. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_midi_control ( tsf * f , int channel , int controller , int control_value )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_midi_control`](../audio.lm2#L589):**

```lm2
audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
```

**Implementation in header:** [tsf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1985) · [LMX adapter: audio.lm2:580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-580)

Source: [tsf.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-235) · [LMX adapter: audio.lm2:580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-580)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_194ec59560ebb39f"></a>
## `tsf_channel_note_off`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `key` | `int` | MIDI note number from 0 to 127; 60 denotes middle C. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_channel_note_off ( tsf * f , int channel , int key )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_channel_note_off`](../audio.lm2#L474):**

```lm2
audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
```

**Implementation in header:** [tsf.h:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1943) · [LMX adapter: audio.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-466)

Source: [tsf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-229) · [LMX adapter: audio.lm2:466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-466)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_3c0f79d2ff75cf11"></a>
## `tsf_channel_note_off_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_channel_note_off_all ( tsf * f , int channel )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_channel_note_off_all`](../audio.lm2#L364):**

```lm2
audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
```

**Implementation in header:** [tsf.h:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1968) · [LMX adapter: audio.lm2:357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

Source: [tsf.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-230) · [LMX adapter: audio.lm2:357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_b32accd926dcfba4"></a>
## `tsf_channel_note_on`

Start or stop playing notes on a channel (needs channel preset to be set) (tsf_channel_note_on returns 0 on allocation failure of new voice, otherwise 1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | channel number |
| `key` | `int` | note value between 0 and 127 (60 being middle C) |
| `vel` | `float` | velocity as a float between 0.0 (equal to note off) and 1.0 (full) |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_note_on ( tsf * f , int channel , int key , float vel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_note_on`](../audio.lm2#L532):**

```lm2
audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
```

**Implementation in header:** [tsf.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1931) · [LMX adapter: audio.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-520)

Source: [tsf.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-223) · [LMX adapter: audio.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-520) · [tsf.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-228) · [LMX adapter: audio.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-520)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4e5ebb1de501f411"></a>
## `tsf_channel_set_bank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_bank ( tsf * f , int channel , int bank )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_bank`](../audio.lm2#L450):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
```

**Implementation in header:** [tsf.h:1834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1834) · [LMX adapter: audio.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-442)

Source: [tsf.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-214) · [LMX adapter: audio.lm2:442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-442)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_a524fcfe5fcab86e"></a>
## `tsf_channel_set_bank_preset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_bank_preset ( tsf * f , int channel , int bank , int preset_number )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_bank_preset`](../audio.lm2#L576):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
```

**Implementation in header:** [tsf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1842) · [LMX adapter: audio.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-567)

Source: [tsf.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-215) · [LMX adapter: audio.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_04728fc46dade23e"></a>
## `tsf_channel_set_pan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `pan` | `float` | Stereo pan: 0 is left, 1 is right, and 0.5 is the centre. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_pan ( tsf * f , int channel , float pan )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_pan`](../audio.lm2#L398):**

```lm2
audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
```

**Implementation in header:** [tsf.h:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1854) · [LMX adapter: audio.lm2:389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-389)

Source: [tsf.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-216) · [LMX adapter: audio.lm2:389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-389)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_85d6991570e2b95d"></a>
## `tsf_channel_set_pitchrange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `pitch_range` | `float` | Pitch-wheel excursion in semitones in either direction from the centre. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_pitchrange ( tsf * f , int channel , float pitch_range )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_pitchrange`](../audio.lm2#L411):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
```

**Implementation in header:** [tsf.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1895) · [LMX adapter: audio.lm2:402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-402)

Source: [tsf.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-219) · [LMX adapter: audio.lm2:402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-402)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_146b47c5e1f98ed6"></a>
## `tsf_channel_set_pitchwheel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `pitch_wheel` | `int` | Pitch-wheel position from 0 to 16383; 8192 is the unshifted centre. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_pitchwheel ( tsf * f , int channel , int pitch_wheel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_pitchwheel`](../audio.lm2#L486):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
```

**Implementation in header:** [tsf.h:1885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1885) · [LMX adapter: audio.lm2:478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-478)

Source: [tsf.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-218) · [LMX adapter: audio.lm2:478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-478)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_3516db733864dbaa"></a>
## `tsf_channel_set_presetindex`

Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | channel number |
| `preset_index` | `int` | preset index >= 0 and < tsf_get_presetcount() |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_presetindex ( tsf * f , int channel , int preset_index )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_presetindex`](../audio.lm2#L502):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
```

<details>
<summary>Details from the library documentation</summary>

Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

</details>

**Implementation in header:** [tsf.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1804) · [LMX adapter: audio.lm2:490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-490)

Source: [tsf.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-198) · [LMX adapter: audio.lm2:490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-490) · [tsf.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-212) · [LMX adapter: audio.lm2:490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-490)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_d6e4eae2c1006f2f"></a>
## `tsf_channel_set_presetnumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |
| `CPP_DEFAULT0` | `int_flag_mididrums` | Drum-channel flag: zero selects ordinary instrument rules; nonzero applies MIDI percussion-channel preset rules. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_presetnumber ( tsf * f , int channel , int preset_number , int flag_mididrums CPP_DEFAULT0 )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_presetnumber`](../audio.lm2#L605):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
```

**Implementation in header:** [tsf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1812) · [LMX adapter: audio.lm2:594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-594)

Source: [tsf.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-213) · [LMX adapter: audio.lm2:594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-594)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_1bde72d49baceb0f"></a>
## `tsf_channel_set_sustain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `flag_sustain` | `int` | Nonzero enables the sustain pedal; zero releases sustained notes and disables sustain. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_sustain ( tsf * f , int channel , int flag_sustain )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_sustain`](../audio.lm2#L462):**

```lm2
audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
```

**Implementation in header:** [tsf.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1915) · [LMX adapter: audio.lm2:454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-454)

Source: [tsf.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-221) · [LMX adapter: audio.lm2:454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-454)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_881b6b9fbdd9bf25"></a>
## `tsf_channel_set_tuning`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `tuning` | `float` | Channel tuning shift in semitones relative to the standard tuning. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_tuning ( tsf * f , int channel , float tuning )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_tuning`](../audio.lm2#L424):**

```lm2
audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
```

**Implementation in header:** [tsf.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1905) · [LMX adapter: audio.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-415)

Source: [tsf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-220) · [LMX adapter: audio.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-415)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e0247e4e8de2c29a"></a>
## `tsf_channel_set_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |
| `volume` | `float` | Linear channel-volume multiplier; 1 is the unattenuated level. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_set_volume ( tsf * f , int channel , float volume )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_volume`](../audio.lm2#L437):**

```lm2
audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
```

**Implementation in header:** [tsf.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1871) · [LMX adapter: audio.lm2:428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-428)

Source: [tsf.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-217) · [LMX adapter: audio.lm2:428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-428)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_de912829bc4d2845"></a>
## `tsf_channel_sounds_off_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_channel_sounds_off_all ( tsf * f , int channel )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_channel_sounds_off_all`](../audio.lm2#L370):**

```lm2
audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
```

**Implementation in header:** [tsf.h:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1977) · [LMX adapter: audio.lm2:357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

Source: [tsf.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-231) · [LMX adapter: audio.lm2:357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-357)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_25392c31f14654c5"></a>
## `tsf_close`

Free the memory related to this tsf instance

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_close ( tsf * f )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_close`](../audio.lm2#L747):**

```lm2
audio\TinySoundFont\tsf_close(input_f)
```

**Implementation in header:** [tsf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1478) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

Source: [tsf.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-98) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741) · [tsf.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-99) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_df9a966c4510b295"></a>
## `tsf_copy`

Copy a tsf instance from an existing one, use tsf_close to close it as well. All copied tsf instances and their original instance are linked, and share the underlying soundfont. This allows loading a soundfont only once, but using it for multiple independent playbacks. (This function isn't thread-safe without locking.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_copy ( tsf * f )
```

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_copy`](../audio.lm2#L771):**

```lm2
audio\TinySoundFont\tsf_copy(input_f)
```

**Implementation in header:** [tsf.h:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1458) · [LMX adapter: audio.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-763)

Source: [tsf.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-92) · [LMX adapter: audio.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-763) · [tsf.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-96) · [LMX adapter: audio.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_1c8aa7870cef8a56"></a>
## `tsf_get_presetcount`

Returns the number of presets in the loaded SoundFont

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `const: @tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetcount ( const tsf * f )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_get_presetcount`](../audio.lm2#L671):**

```lm2
audio\TinySoundFont\tsf_get_presetcount(input_f)
```

<a id="worked-capi_1c8aa7870cef8a56"></a>
**LMX example · `tsf_get_presetcount`**

Collect the inputs of `tsf_get_presetcount` in one method description.

```lm2
ReadTsfGetPresetcount:
    const: @audio\TinySoundFont\tsf: f
    return: audio\TinySoundFont\TSFDEF_int
    run:
        return: audio\TinySoundFont\tsf_get_presetcount(f)
```

Calling `run` yields a `TSFDEF_int` value that another method of the same input type can receive.

**Implementation in header:** [tsf.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1513) · [LMX adapter: audio.lm2:665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-665)

Source: [tsf.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-107) · [LMX adapter: audio.lm2:665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-665) · [tsf.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-108) · [LMX adapter: audio.lm2:665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-665)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_486b056f147d2cf9"></a>
## `tsf_get_presetindex`

Returns the preset index from a bank and preset number, or -1 if it does not exist in the loaded SoundFont

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `const: @tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetindex ( const tsf * f , int bank , int preset_number )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_get_presetindex`](../audio.lm2#L229):**

```lm2
audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
```

**Implementation in header:** [tsf.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1503) · [LMX adapter: audio.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-220)

Source: [tsf.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-104) · [LMX adapter: audio.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-220) · [tsf.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-105) · [LMX adapter: audio.lm2:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-220)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8a4eb5f102dd917f"></a>
## `tsf_get_presetname`

Returns the name of a preset index >= 0 and < tsf_get_presetcount()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `const: @tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `preset_index` | `int` | Zero-based index in the loaded SoundFont's preset array. † |

**LMX result type:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_get_presetname ( const tsf * f , int preset_index )
```

**Native result:** `TSFDEF const char *`.

**Call shape [`tsf_get_presetname`](../audio.lm2#L215):**

```lm2
audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
```

**Implementation in header:** [tsf.h:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1518) · [LMX adapter: audio.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-207)

Source: [tsf.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-110) · [LMX adapter: audio.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-207) · [tsf.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-111) · [LMX adapter: audio.lm2:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-207)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_2d1cec361388f64c"></a>
## `tsf_load`

Generic SoundFont loading method using the stream structure above

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@struct_tsf_stream` | Input stream with custom context and callbacks for reading bytes and skipping forward. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load ( struct tsf_stream * stream )
```

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_load`](../audio.lm2#L704):**

```lm2
audio\TinySoundFont\tsf_load(input_stream)
```

**Implementation in header:** [tsf.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1361) · [LMX adapter: audio.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-697)

Source: [tsf.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-89) · [LMX adapter: audio.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-697) · [tsf.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-90) · [LMX adapter: audio.lm2:697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-697)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_eff01f1da4cf7ae6"></a>
## `tsf_load_filename`

Directly load a SoundFont from a .sf2 file path

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_filename ( const char * filename )
```

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_load_filename`](../audio.lm2#L129):**

```lm2
audio\TinySoundFont\tsf_load_filename(input_filename)
```

**Implementation in header:** [tsf.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-351) · [LMX adapter: audio.lm2:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-123)

Source: [tsf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-69) · [LMX adapter: audio.lm2:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-123) · [tsf.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-70) · [LMX adapter: audio.lm2:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-123)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bc1551804c844b00"></a>
## `tsf_load_memory`

Load a SoundFont from a block of memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | Memory containing a SoundFont SF2 bank. † |
| `size` | `int` | Number of bytes available in the input file buffer. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_memory ( const void * buffer , int size )
```

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_load_memory`](../audio.lm2#L202):**

```lm2
audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
```

**Implementation in header:** [tsf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-375) · [LMX adapter: audio.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-194)

Source: [tsf.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-73) · [LMX adapter: audio.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-194) · [tsf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-74) · [LMX adapter: audio.lm2:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-194)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e7488aa46dd5910f"></a>
## `tsf_note_off`

Stop playing a note (bank_note_off returns 0 if preset does not exist, otherwise 1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `preset_index` | `int` | Zero-based index in the loaded SoundFont's preset array. † |
| `key` | `int` | MIDI note number from 0 to 127; 60 denotes middle C. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_note_off ( tsf * f , int preset_index , int key )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_note_off`](../audio.lm2#L515):**

```lm2
audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
```

**Implementation in header:** [tsf.h:1667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1667) · [LMX adapter: audio.lm2:506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-506)

Source: [tsf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-178) · [LMX adapter: audio.lm2:506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-506) · [tsf.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-180) · [LMX adapter: audio.lm2:506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-506)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7b29f6374cd9f265"></a>
## `tsf_note_off_all`

Stop playing all notes (end with sustain and release)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_note_off_all ( tsf * f )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_note_off_all`](../audio.lm2#L753):**

```lm2
audio\TinySoundFont\tsf_note_off_all(input_f)
```

**Implementation in header:** [tsf.h:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1695) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

Source: [tsf.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-183) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741) · [tsf.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-184) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ed4d04c2447d0540"></a>
## `tsf_note_on`

Start playing a note bank: instrument bank number (alternative to preset_index) preset_number: preset number (alternative to preset_index) (tsf_note_on returns 0 if the allocation of a new voice failed, otherwise 1) (tsf_bank_note_on returns 0 if preset does not exist or allocation failed, otherwise 1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `preset_index` | `int` | preset index >= 0 and < tsf_get_presetcount() |
| `key` | `int` | note value between 0 and 127 (60 being middle C) |
| `vel` | `float` | velocity as a float between 0.0 (equal to note off) and 1.0 (full) |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_note_on ( tsf * f , int preset_index , int key , float vel )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_note_on`](../audio.lm2#L549):**

```lm2
audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
```

**Implementation in header:** [tsf.h:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1553) · [LMX adapter: audio.lm2:536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-536)

Source: [tsf.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-167) · [LMX adapter: audio.lm2:536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-536) · [tsf.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-175) · [LMX adapter: audio.lm2:536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-536)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_eb73428d6a125c45"></a>
## `tsf_render_float`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `buffer` | `@float` | Output floating-point sample buffer, with space for samples multiplied by the output channel count. † |
| `samples` | `int` | Number of output sample positions per channel to synthesize; stereo requires twice as many scalar buffer elements. † |
| `CPP_DEFAULT0` | `int_flag_mixing` | Mixing flag: zero clears the output buffer before rendering; nonzero adds audio to its existing contents. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_render_float ( tsf * f , float * buffer , int samples , int flag_mixing CPP_DEFAULT0 )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_render_float`](../audio.lm2#L640):**

```lm2
audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

**Implementation in header:** [tsf.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1738) · [LMX adapter: audio.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-626)

Source: [tsf.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-196) · [LMX adapter: audio.lm2:626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-626)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_35a64b7fc0b0dff8"></a>
## `tsf_render_short`

Render output samples into a buffer You can either render as signed 16-bit values (tsf_render_short) or as 32-bit float values (tsf_render_float) flag_mixing: if 0 clear the buffer first, otherwise mix into existing data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `buffer` | `@short` | target buffer of size samples * output_channels * sizeof(type) |
| `samples` | `int` | number of samples to render |
| `CPP_DEFAULT0` | `int_flag_mixing` | Mixing flag: zero clears the output buffer before rendering; nonzero adds audio to its existing contents. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_render_short ( tsf * f , short * buffer , int samples , int flag_mixing CPP_DEFAULT0 )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_render_short`](../audio.lm2#L660):**

```lm2
audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

**Implementation in header:** [tsf.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1710) · [LMX adapter: audio.lm2:645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-645)

Source: [tsf.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-189) · [LMX adapter: audio.lm2:645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-645) · [tsf.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-195) · [LMX adapter: audio.lm2:645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-645)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_67ce18d22980401c"></a>
## `tsf_reset`

Stop all playing notes immediately and reset all channel parameters

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_reset ( tsf * f )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_reset`](../audio.lm2#L759):**

```lm2
audio\TinySoundFont\tsf_reset(input_f)
```

**Implementation in header:** [tsf.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1494) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

Source: [tsf.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-101) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741) · [tsf.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-102) · [LMX adapter: audio.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-741)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bcd2e06d1ba68838"></a>
## `tsf_set_max_voices`

Set the maximum number of voices to play simultaneously Depending on the soundfond, one note can cause many new voices to be started, so don't keep this number too low or otherwise sounds may not play. (tsf_set_max_voices returns 0 if allocation failed, otherwise 1)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `max_voices` | `int` | maximum number to pre-allocate and set the limit to |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_set_max_voices ( tsf * f , int max_voices )
```

**Native result:** `TSFDEF int`.

**Call shape [`tsf_set_max_voices`](../audio.lm2#L384):**

```lm2
audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
```

**Implementation in header:** [tsf.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1540) · [LMX adapter: audio.lm2:374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-374)

Source: [tsf.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-160) · [LMX adapter: audio.lm2:374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-374) · [tsf.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-165) · [LMX adapter: audio.lm2:374](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-374)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7119b990a0e5d12c"></a>
## `tsf_set_output`

Thread safety:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `outputmode` | `enum_TSFOutputMode` | if mono or stereo and how stereo channel data is ordered |
| `samplerate` | `int` | the number of samples per second (output frequency) |
| `CPP_DEFAULT0` | `float_global_gain_db` | Global output gain in decibels: positive values amplify and negative values attenuate. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_set_output ( tsf * f , enum TSFOutputMode outputmode , int samplerate , float global_gain_db CPP_DEFAULT0 )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_set_output`](../audio.lm2#L280):**

```lm2
audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
```

<details>
<summary>Details from the library documentation</summary>

1. Rendering / voices:

Your audio output which calls the tsf_render* functions will most likely
run on a different thread than where the playback tsf_note* functions
are called. In which case some sort of concurrency control like a
mutex needs to be used so they are not called at the same time.
Alternatively, you can pre-allocate a maximum number of voices that can
play simultaneously by calling tsf_set_max_voices after loading.
That way memory re-allocation will not happen during tsf_note_on and
TSF should become mostly thread safe.
There is a theoretical chance that ending notes would negatively influence
a voice that is rendering at the time but it is hard to say.
Also be aware, this has not been tested much.

2. Channels:

Calls to tsf_channel_set_... functions may allocate new channels
if no channel with that number was previously used. Make sure to
create all channels at the beginning as required if you call tsf_render*
from a different thread.

Setup the parameters for the voice render methods
global_gain_db: volume gain in decibels (>0 means higher, <0 means lower)

</details>

**Implementation in header:** [tsf.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1528) · [LMX adapter: audio.lm2:267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-267)

Source: [tsf.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-127) · [LMX adapter: audio.lm2:267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-267) · [tsf.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-154) · [LMX adapter: audio.lm2:267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-267)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_0427211921e9adb4"></a>
## `tsf_set_volume`

Set the global gain as a volume factor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `global_gain` | `float` | the desired volume where 1.0 is 100% |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_set_volume ( tsf * f , float global_gain )
```

**Native result:** `TSFDEF void`.

**Call shape [`tsf_set_volume`](../audio.lm2#L293):**

```lm2
audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
```

**Implementation in header:** [tsf.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1535) · [LMX adapter: audio.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-285)

Source: [tsf.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-156) · [LMX adapter: audio.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-285) · [tsf.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-158) · [LMX adapter: audio.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-285)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)
