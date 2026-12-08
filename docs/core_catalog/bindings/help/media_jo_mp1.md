# media:jo_mp1 — method reference

Pinned source version: `1.00 (upstream date 2014-26-1)`. License: LicenseRef-Public-Domain-Jon-Olick.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_dd7db9a5c2d6654c"></a>
## `jo_read_mp1`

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

public domain Simple, Minimalistic MPEG Layer 1 decoder - http://jonolick.com

Revision History:
1.00 (2014-26-1) Initial release.

Basic usage:
int hz, channels, outputSize;
short *output;
jo_read_mp1(input, inputSize, output, outputSize, hz, channels);
// Do something with the data here
free(output);

**Native result:** `bool`.

**Call shape [`jo_read_mp1`](../audio.lm2#L40072):**

```lm2
audio\jo_mp1\jo_read_mp1(input_input input_inputSize input_output input_outputSize input_hz input_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: MPEG-1 Audio Layer I](https://en.wikipedia.org/wiki/MPEG-1_Audio_Layer_I) · [Author's source: jo_mp1](https://www.jonolick.com/code.html)
