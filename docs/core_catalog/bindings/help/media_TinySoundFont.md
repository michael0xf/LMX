# media:TinySoundFont — method reference

Pinned source version: `header v0.9; pinned commit`. License: MIT (TinySoundFont); Zlib (TinyMidiLoader, embedded in tml.h).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_5afbbd2e0744d75a"></a>
## `tml_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tml_message` | First message of the linked list of loaded MIDI events, with event timing and channel data. † |

**LMX result type:** `TMLDEF_void`.

```c
TMLDEF void tml_free ( tml_message * f )
```

Free all the memory of the linked message list (can also call free() manually)

**Native result:** `TMLDEF void`.

**Call shape [`tml_free`](../audio.lm2#L714):**

```lm2
audio\TinySoundFont\tml_free(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-522)

Source: [tml.h:140](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L140) · [tml.h:141](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L141)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_4ad8a8d6d2152512"></a>
## `tml_get_info`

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

Get infos about this loaded MIDI file, returns the note count NULL can be passed for any output value pointer if not needed. (i.e. 1 if channel 15 is used but no other)

**Native result:** `TMLDEF int`.

**Call shape [`tml_get_info`](../audio.lm2#L252):**

```lm2
audio\TinySoundFont\tml_get_info(input_first_message input_used_channels input_used_programs input_total_notes input_time_first_note input_time_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-491)

Source: [tml.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L127) · [tml.h:135](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L135)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7a84557756d9192b"></a>
## `tml_get_tempo_value`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `set_tempo_message` | `@tml_message` | MIDI tempo-change message whose tempo is read in microseconds per quarter note. † |

**LMX result type:** `TMLDEF_int`.

```c
TMLDEF int tml_get_tempo_value ( tml_message * set_tempo_message )
```

Read the tempo (microseconds per quarter note) value from a message with the type TML_SET_TEMPO

**Native result:** `TMLDEF int`.

**Call shape [`tml_get_tempo_value`](../audio.lm2#L724):**

```lm2
audio\TinySoundFont\tml_get_tempo_value(input_set_tempo_message)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-514)

Source: [tml.h:137](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L137) · [tml.h:138](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L138)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ddc63b9a40b06947"></a>
## `tml_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@struct_tml_stream` | MIDI input stream containing a byte-read callback and its custom context. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load ( struct tml_stream * stream )
```

Generic Midi loading method using the stream structure above

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load`](../audio.lm2#L683):**

```lm2
audio\TinySoundFont\tml_load(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-384)

Source: [tml.h:153](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L153) · [tml.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L154)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_c493c7a42dd2b68f"></a>
## `tml_load_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_filename ( const char * filename )
```

Directly load a MIDI file from a .mid file path

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load_filename`](../audio.lm2#L103):**

```lm2
audio\TinySoundFont\tml_load_filename(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-210)

Source: [tml.h:120](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L120) · [tml.h:121](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L121)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8f224458342e90f4"></a>
## `tml_load_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | Memory containing an encoded MIDI file. † |
| `size` | `int` | Number of bytes available in the input file buffer. † |

**LMX result type:** `@TMLDEF_tml_message`.

```c
TMLDEF tml_message * tml_load_memory ( const void * buffer , int size )
```

Load a MIDI file from a block of memory

**Native result:** `TMLDEF tml_message *`.

**Call shape [`tml_load_memory`](../audio.lm2#L176):**

```lm2
audio\TinySoundFont\tml_load_memory(input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-229)

Source: [tml.h:124](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L124) · [tml.h:125](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L125)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tml.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftml.h&lang=en#line-486)

Source: [tml.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tml.h#L158)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_f2e9ece13cafbdf3"></a>
## `tsf_active_voice_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_active_voice_count ( tsf * f )
```

Returns the number of active voices

**Native result:** `TSFDEF int`.

**Call shape [`tsf_active_voice_count`](../audio.lm2#L735):**

```lm2
audio\TinySoundFont\tsf_active_voice_count(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1702)

Source: [tsf.h:186](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L186) · [tsf.h:187](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L187)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_85175a4c92ab2315"></a>
## `tsf_bank_get_presetname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |

**LMX result type:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_bank_get_presetname ( const tsf * f , int bank , int preset_number )
```

Returns the name of a preset by bank and preset number

**Native result:** `TSFDEF const char *`.

**Call shape [`tsf_bank_get_presetname`](../audio.lm2#L230):**

```lm2
audio\TinySoundFont\tsf_bank_get_presetname(input_f input_bank input_preset_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1523)

Source: [tsf.h:113](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L113) · [tsf.h:114](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L114)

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

**Call shape [`tsf_bank_note_off`](../audio.lm2#L562):**

```lm2
audio\TinySoundFont\tsf_bank_note_off(input_f input_bank input_preset_number input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1687)

Source: [tsf.h:181](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L181)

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

**Call shape [`tsf_bank_note_on`](../audio.lm2#L626):**

```lm2
audio\TinySoundFont\tsf_bank_note_on(input_f input_bank input_preset_number input_key input_vel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1660)

Source: [tsf.h:176](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L176)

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

**Call shape [`tsf_channel_get_pan`](../audio.lm2#L294):**

```lm2
audio\TinySoundFont\tsf_channel_get_pan(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2050)

Source: [tsf.h:241](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L241)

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

**Call shape [`tsf_channel_get_pitchrange`](../audio.lm2#L300):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchrange(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2065)

Source: [tsf.h:244](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L244)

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

**Call shape [`tsf_channel_get_pitchwheel`](../audio.lm2#L323):**

```lm2
audio\TinySoundFont\tsf_channel_get_pitchwheel(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2060)

Source: [tsf.h:243](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L243)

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

**Call shape [`tsf_channel_get_preset_bank`](../audio.lm2#L329):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_bank(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2040)

Source: [tsf.h:239](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L239)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e497da609bd35e47"></a>
## `tsf_channel_get_preset_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `channel` | `int` | Synthesizer channel selecting its current preset, controllers and active notes. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_channel_get_preset_index ( tsf * f , int channel )
```

Get current values set on the channels

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_get_preset_index`](../audio.lm2#L336):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_index(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2035)

Source: [tsf.h:237](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L237) · [tsf.h:238](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L238)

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

**Call shape [`tsf_channel_get_preset_number`](../audio.lm2#L342):**

```lm2
audio\TinySoundFont\tsf_channel_get_preset_number(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2045)

Source: [tsf.h:240](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L240)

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

**Call shape [`tsf_channel_get_tuning`](../audio.lm2#L306):**

```lm2
audio\TinySoundFont\tsf_channel_get_tuning(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2070)

Source: [tsf.h:245](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L245)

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

**Call shape [`tsf_channel_get_volume`](../audio.lm2#L312):**

```lm2
audio\TinySoundFont\tsf_channel_get_volume(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-2055)

Source: [tsf.h:242](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L242)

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

**Call shape [`tsf_channel_midi_control`](../audio.lm2#L592):**

```lm2
audio\TinySoundFont\tsf_channel_midi_control(input_f input_channel input_controller input_control_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1985)

Source: [tsf.h:235](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L235)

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

**Call shape [`tsf_channel_note_off`](../audio.lm2#L466):**

```lm2
audio\TinySoundFont\tsf_channel_note_off(input_f input_channel input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1943)

Source: [tsf.h:229](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L229)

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

**Call shape [`tsf_channel_note_off_all`](../audio.lm2#L353):**

```lm2
audio\TinySoundFont\tsf_channel_note_off_all(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1968)

Source: [tsf.h:230](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L230)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_b32accd926dcfba4"></a>
## `tsf_channel_note_on`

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

Start or stop playing notes on a channel (needs channel preset to be set) (tsf_channel_note_on returns 0 on allocation failure of new voice, otherwise 1)

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_note_on`](../audio.lm2#L528):**

```lm2
audio\TinySoundFont\tsf_channel_note_on(input_f input_channel input_key input_vel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1931)

Source: [tsf.h:223](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L223) · [tsf.h:228](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L228)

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

**Call shape [`tsf_channel_set_bank`](../audio.lm2#L440):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank(input_f input_channel input_bank)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1834)

Source: [tsf.h:214](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L214)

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

**Call shape [`tsf_channel_set_bank_preset`](../audio.lm2#L577):**

```lm2
audio\TinySoundFont\tsf_channel_set_bank_preset(input_f input_channel input_bank input_preset_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1842)

Source: [tsf.h:215](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L215)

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

**Call shape [`tsf_channel_set_pan`](../audio.lm2#L387):**

```lm2
audio\TinySoundFont\tsf_channel_set_pan(input_f input_channel input_pan)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1854)

Source: [tsf.h:216](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L216)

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

**Call shape [`tsf_channel_set_pitchrange`](../audio.lm2#L400):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchrange(input_f input_channel input_pitch_range)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1895)

Source: [tsf.h:219](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L219)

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

**Call shape [`tsf_channel_set_pitchwheel`](../audio.lm2#L479):**

```lm2
audio\TinySoundFont\tsf_channel_set_pitchwheel(input_f input_channel input_pitch_wheel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1885)

Source: [tsf.h:218](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L218)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_3516db733864dbaa"></a>
## `tsf_channel_set_presetindex`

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

Higher level channel based functions, set up channel parameters preset_number: preset number (alternative to preset_index) flag_mididrums: 0 for normal channels, otherwise apply MIDI drum channel rules bank: instrument bank number (alternative to preset_index) pan: stereo panning value from 0.0 (left) to 1.0 (right) (default 0.5 center) volume: linear volume scale factor (default 1.0 full) pitch_wheel: pitch wheel position 0 to 16383 (default 8192 unpitched) pitch_range: range of the pitch wheel in semitones (default 2.0, total +/- 2 semitones) tuning: tuning of all playing voices in semitones (default 0.0, standard (A440) tuning) flag_sustain: 0 to end notes that were held sustained and disable holding sustain otherwise enable it (tsf_set_preset_number and set_bank_preset return 0 if preset does not exist, otherwise 1) (tsf_channel_set_... return 0 if a new channel needed allocation and that failed, otherwise 1)

**Native result:** `TSFDEF int`.

**Call shape [`tsf_channel_set_presetindex`](../audio.lm2#L496):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetindex(input_f input_channel input_preset_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1804)

Source: [tsf.h:198](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L198) · [tsf.h:212](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L212)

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

**Call shape [`tsf_channel_set_presetnumber`](../audio.lm2#L608):**

```lm2
audio\TinySoundFont\tsf_channel_set_presetnumber(input_f input_channel input_preset_number input_CPP_DEFAULT0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1812)

Source: [tsf.h:213](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L213)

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

**Call shape [`tsf_channel_set_sustain`](../audio.lm2#L453):**

```lm2
audio\TinySoundFont\tsf_channel_set_sustain(input_f input_channel input_flag_sustain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1915)

Source: [tsf.h:221](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L221)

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

**Call shape [`tsf_channel_set_tuning`](../audio.lm2#L413):**

```lm2
audio\TinySoundFont\tsf_channel_set_tuning(input_f input_channel input_tuning)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1905)

Source: [tsf.h:220](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L220)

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

**Call shape [`tsf_channel_set_volume`](../audio.lm2#L426):**

```lm2
audio\TinySoundFont\tsf_channel_set_volume(input_f input_channel input_volume)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1871)

Source: [tsf.h:217](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L217)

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

**Call shape [`tsf_channel_sounds_off_all`](../audio.lm2#L359):**

```lm2
audio\TinySoundFont\tsf_channel_sounds_off_all(input_f input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1977)

Source: [tsf.h:231](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L231)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Stereophonic sound](https://en.wikipedia.org/wiki/Stereophonic_sound) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_25392c31f14654c5"></a>
## `tsf_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_close ( tsf * f )
```

Free the memory related to this tsf instance

**Native result:** `TSFDEF void`.

**Call shape [`tsf_close`](../audio.lm2#L745):**

```lm2
audio\TinySoundFont\tsf_close(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1478)

Source: [tsf.h:98](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L98) · [tsf.h:99](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L99)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_df9a966c4510b295"></a>
## `tsf_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_copy ( tsf * f )
```

Copy a tsf instance from an existing one, use tsf_close to close it as well. All copied tsf instances and their original instance are linked, and share the underlying soundfont. This allows loading a soundfont only once, but using it for multiple independent playbacks. (This function isn't thread-safe without locking.)

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_copy`](../audio.lm2#L769):**

```lm2
audio\TinySoundFont\tsf_copy(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1458)

Source: [tsf.h:92](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L92) · [tsf.h:96](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L96)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_1c8aa7870cef8a56"></a>
## `tsf_get_presetcount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetcount ( const tsf * f )
```

Returns the number of presets in the loaded SoundFont

**Native result:** `TSFDEF int`.

**Call shape [`tsf_get_presetcount`](../audio.lm2#L672):**

```lm2
audio\TinySoundFont\tsf_get_presetcount(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1513)

Source: [tsf.h:107](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L107) · [tsf.h:108](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L108)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_486b056f147d2cf9"></a>
## `tsf_get_presetindex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `bank` | `int` | SoundFont instrument-bank number used to select a preset. † |
| `preset_number` | `int` | Preset number within the selected SoundFont bank. † |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_get_presetindex ( const tsf * f , int bank , int preset_number )
```

Returns the preset index from a bank and preset number, or -1 if it does not exist in the loaded SoundFont

**Native result:** `TSFDEF int`.

**Call shape [`tsf_get_presetindex`](../audio.lm2#L216):**

```lm2
audio\TinySoundFont\tsf_get_presetindex(input_f input_bank input_preset_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1503)

Source: [tsf.h:104](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L104) · [tsf.h:105](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L105)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_8a4eb5f102dd917f"></a>
## `tsf_get_presetname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@const_tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `preset_index` | `int` | Zero-based index in the loaded SoundFont's preset array. † |

**LMX result type:** `@TSFDEF_const_char`.

```c
TSFDEF const char * tsf_get_presetname ( const tsf * f , int preset_index )
```

Returns the name of a preset index >= 0 and < tsf_get_presetcount()

**Native result:** `TSFDEF const char *`.

**Call shape [`tsf_get_presetname`](../audio.lm2#L201):**

```lm2
audio\TinySoundFont\tsf_get_presetname(input_f input_preset_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1518)

Source: [tsf.h:110](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L110) · [tsf.h:111](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L111)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_2d1cec361388f64c"></a>
## `tsf_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stream` | `@struct_tsf_stream` | Input stream with custom context and callbacks for reading bytes and skipping forward. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load ( struct tsf_stream * stream )
```

Generic SoundFont loading method using the stream structure above

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_load`](../audio.lm2#L703):**

```lm2
audio\TinySoundFont\tsf_load(input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1361)

Source: [tsf.h:89](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L89) · [tsf.h:90](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L90)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_eff01f1da4cf7ae6"></a>
## `tsf_load_filename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_filename ( const char * filename )
```

Directly load a SoundFont from a .sf2 file path

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_load_filename`](../audio.lm2#L113):**

```lm2
audio\TinySoundFont\tsf_load_filename(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-351)

Source: [tsf.h:69](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L69) · [tsf.h:70](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L70)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bc1551804c844b00"></a>
## `tsf_load_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | Memory containing a SoundFont SF2 bank. † |
| `size` | `int` | Number of bytes available in the input file buffer. † |

**LMX result type:** `@TSFDEF_tsf`.

```c
TSFDEF tsf * tsf_load_memory ( const void * buffer , int size )
```

Load a SoundFont from a block of memory

**Native result:** `TSFDEF tsf *`.

**Call shape [`tsf_load_memory`](../audio.lm2#L188):**

```lm2
audio\TinySoundFont\tsf_load_memory(input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-375)

Source: [tsf.h:73](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L73) · [tsf.h:74](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L74)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_e7488aa46dd5910f"></a>
## `tsf_note_off`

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

Stop playing a note (bank_note_off returns 0 if preset does not exist, otherwise 1)

**Native result:** `TSFDEF void`.

**Call shape [`tsf_note_off`](../audio.lm2#L510):**

```lm2
audio\TinySoundFont\tsf_note_off(input_f input_preset_index input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1667)

Source: [tsf.h:178](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L178) · [tsf.h:180](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7b29f6374cd9f265"></a>
## `tsf_note_off_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_note_off_all ( tsf * f )
```

Stop playing all notes (end with sustain and release)

**Native result:** `TSFDEF void`.

**Call shape [`tsf_note_off_all`](../audio.lm2#L751):**

```lm2
audio\TinySoundFont\tsf_note_off_all(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1695)

Source: [tsf.h:183](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L183) · [tsf.h:184](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L184)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_ed4d04c2447d0540"></a>
## `tsf_note_on`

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

Start playing a note bank: instrument bank number (alternative to preset_index) preset_number: preset number (alternative to preset_index) (tsf_note_on returns 0 if the allocation of a new voice failed, otherwise 1) (tsf_bank_note_on returns 0 if preset does not exist or allocation failed, otherwise 1)

**Native result:** `TSFDEF int`.

**Call shape [`tsf_note_on`](../audio.lm2#L546):**

```lm2
audio\TinySoundFont\tsf_note_on(input_f input_preset_index input_key input_vel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1553)

Source: [tsf.h:167](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L167) · [tsf.h:175](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L175)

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

**Call shape [`tsf_render_float`](../audio.lm2#L642):**

```lm2
audio\TinySoundFont\tsf_render_float(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1738)

Source: [tsf.h:196](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L196)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_35a64b7fc0b0dff8"></a>
## `tsf_render_short`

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

Render output samples into a buffer You can either render as signed 16-bit values (tsf_render_short) or as 32-bit float values (tsf_render_float) flag_mixing: if 0 clear the buffer first, otherwise mix into existing data

**Native result:** `TSFDEF void`.

**Call shape [`tsf_render_short`](../audio.lm2#L661):**

```lm2
audio\TinySoundFont\tsf_render_short(input_f input_buffer input_samples input_CPP_DEFAULT0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1710)

Source: [tsf.h:189](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L189) · [tsf.h:195](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L195)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_67ce18d22980401c"></a>
## `tsf_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_reset ( tsf * f )
```

Stop all playing notes immediately and reset all channel parameters

**Native result:** `TSFDEF void`.

**Call shape [`tsf_reset`](../audio.lm2#L757):**

```lm2
audio\TinySoundFont\tsf_reset(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1494)

Source: [tsf.h:101](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L101) · [tsf.h:102](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L102)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_bcd2e06d1ba68838"></a>
## `tsf_set_max_voices`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `max_voices` | `int` | maximum number to pre-allocate and set the limit to |

**LMX result type:** `TSFDEF_int`.

```c
TSFDEF int tsf_set_max_voices ( tsf * f , int max_voices )
```

Set the maximum number of voices to play simultaneously Depending on the soundfond, one note can cause many new voices to be started, so don't keep this number too low or otherwise sounds may not play. (tsf_set_max_voices returns 0 if allocation failed, otherwise 1)

**Native result:** `TSFDEF int`.

**Call shape [`tsf_set_max_voices`](../audio.lm2#L373):**

```lm2
audio\TinySoundFont\tsf_set_max_voices(input_f input_max_voices)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1540)

Source: [tsf.h:160](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L160) · [tsf.h:165](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L165)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_7119b990a0e5d12c"></a>
## `tsf_set_output`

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

Thread safety:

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

**Native result:** `TSFDEF void`.

**Call shape [`tsf_set_output`](../audio.lm2#L269):**

```lm2
audio\TinySoundFont\tsf_set_output(input_f input_outputmode input_samplerate input_CPP_DEFAULT0)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1528)

Source: [tsf.h:127](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L127) · [tsf.h:154](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L154)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)


<a id="method-capi_0427211921e9adb4"></a>
## `tsf_set_volume`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@tsf` | SoundFont synthesizer state, including its instruments and voices. † |
| `global_gain` | `float` | the desired volume where 1.0 is 100% |

**LMX result type:** `TSFDEF_void`.

```c
TSFDEF void tsf_set_volume ( tsf * f , float global_gain )
```

Set the global gain as a volume factor

**Native result:** `TSFDEF void`.

**Call shape [`tsf_set_volume`](../audio.lm2#L282):**

```lm2
audio\TinySoundFont\tsf_set_volume(input_f input_global_gain)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [tsf.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinysoundfont%2Ftsf.h&lang=en#line-1535)

Source: [tsf.h:156](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L156) · [tsf.h:158](https://github.com/schellingb/TinySoundFont/blob/a3621a19c6504885cd9583e6e26c35bc954fc8ec/tsf.h#L158)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: SoundFont](https://en.wikipedia.org/wiki/SoundFont) · [Wikipedia: MIDI](https://en.wikipedia.org/wiki/MIDI) · [Repository: TinySoundFont](https://github.com/schellingb/TinySoundFont)
