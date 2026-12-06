# media:jo_mp1 — method reference

Pinned source version: `1.00 (upstream date 2014-26-1)`. License: LicenseRef-Public-Domain-Jon-Olick.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_dd7db9a5c2d6654c"></a>
## `jo_read_mp1`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | Parameter of the source C declaration. |
| `inputSize` | `int` | Parameter of the source C declaration. |
| `output` | `short * *` | Parameter of the source C declaration. |
| `outputSize` | `int *` | Parameter of the source C declaration. |
| `hz` | `int *` | Parameter of the source C declaration. |
| `channels` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
audio\jo_mp1\jo_read_mp1(input := input_input; inputSize := input_inputSize; output := input_output; outputSize := input_outputSize; hz := input_hz; channels := input_channels)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_mp1.cpp:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L1) · [jo_mp1.cpp:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mp1/jo_mp1.cpp#L18)
