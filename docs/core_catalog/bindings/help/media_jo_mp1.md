# media:jo_mp1 — method reference

Pinned source version: `1.00 (upstream date 2014-26-1)`. License: LicenseRef-Public-Domain-Jon-Olick.

<a id="example"></a>
## LMX example · `jo_read_mp1`

The first bytes `FF F0` look like a possible audio frame. Follow them with six zero bytes. Supply a null sample pointer slot and space for count, rate and channels.

```lm2
CheckAudioHeader:
    const_void_ptr: data
    @@short: samples
    @int: sampleCount
    @int: rate
    @int: channels
    return: native_bool
    run:
        int: length 8
        return: audio\jo_mp1\jo_read_mp1(data length samples sampleCount rate channels)
```

The decoder rejects the Layer I header and clears the sample count. The first two bytes alone cannot identify a frame.

[`jo_read_mp1`](#method-capi_dd7db9a5c2d6654c)

## Practical examples

- [Decode a silent MPEG Layer I frame](#scenario-more_systems_mp1_silent_frame)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_dd7db9a5c2d6654c"></a>
## `jo_read_mp1`

public domain Simple, Minimalistic MPEG Layer 1 decoder - http://jonolick.com

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr` | Input data consumed by the operation. † |
| `inputSize` | `int` | Length or extent of the data referenced by `input`. † |
| `output` | `@@short` | Storage for the result produced by the operation. † |
| `outputSize` | `@int` | Length or extent of the data referenced by `output`. † |
| `hz` | `@int` | Receives the decoded audio sample rate in samples per second per channel. † |
| `channels` | `@int` | Receives the number of channels in the decoded audio. † |

**LMX result type:** `native_bool`.

```c
extern bool jo_read_mp1 ( const void * input , int inputSize , short ** output , int * outputSize , int * hz , int * channels )
```

**Native result:** `bool`.

**Call shape [`jo_read_mp1`](../audio.lm2#L40072):**

```lm2
audio\jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
```

<details>
<summary>Details from the library documentation</summary>

Revision History:
1.00 (2014-26-1) Initial release.

Basic usage:
int hz, channels, outputSize;
short *output;
jo_read_mp1(input, inputSize, output, outputSize, hz, channels);
// Do something with the data here
free(output);

</details>

Source: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MPEG-1 Audio Layer I](https://en.wikipedia.org/wiki/MPEG-1_Audio_Layer_I) · [Author's source: jo_mp1](https://www.jonolick.com/code.html)

<a id="scenario-more_systems_mp1_silent_frame"></a>
**Decode a silent MPEG Layer I frame**

Supply a short MPEG-1 Layer I frame with zero bit allocations across frequency bands. It decodes to silence in two channels.

```lm3
include: "../bindings/audio.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMp1SilentFrame:
    return: int
    run:
        [136]uchar: frame
        Standard\memset(@frame[0] 0 136)
        frame[0] := 0xff
        frame[1] := 0xff
        frame[2] := 0x40
        @short: pcm 0
        int: count 0
        int: rate 0
        int: channels 0
        Standard\assert(audio\jo_mp1\jo_read_mp1(@frame[0] 136 @pcm @count @rate @channels))
        Standard\assert(pcm != 0 && count = 768 && rate = 44100 && channels = 2)
        int: i 0
        while: i < count
            Standard\assert(pcm[i] = 0)
            i += 1
        Standard\free(pcm)
        Standard\puts("MPEG Layer I: 384 silent stereo samples at 44100 Hz")
        return: 0
```

The result contains 768 PCM values: 384 per channel at 44100 Hz. Every value is zero, and the application frees the returned buffer.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mp1_silent_frame.lm3&lang=en&ref=main#line-1)
