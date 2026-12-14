# micro_mlp:tinn — method reference

Pinned source version: `pinned snapshot 2020-11-27`. License: MIT.

<a id="example"></a>
## LMX example · `xttrain`

Use a Tinn network with one input, one hidden neuron and one output. Set weights and biases to zero, input to 0 and target to 0.5. A zero learning rate keeps the weights fixed.

```lm2
FixedPrediction:
    ml\tinn\Tinn: network
    const: @float: inputValues
    const: @float: target
    return: float
    run:
        float: rate := 0.0
        return: ml\tinn\xttrain(network inputValues target rate)
```

The prediction is 0.5 and the resulting loss is zero.

[`xttrain`](#method-capi_4fb2d4d5251fa733)

## Practical examples

- [Two successive sigmoid neurons](#scenario-more_science_two_stage_sigmoid)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nips` | `int` | Number of input features. † |
| `nhid` | `int` | Number of neurons in the single hidden layer. † |
| `nops` | `int` | Number of output neurons. † |

**LMX result type:** `Tinn`.

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Native result:** `Tinn`.

**Call shape [`xtbuild`](../ml.lm2#L7685):**

```lm2
ml\tinn\xtbuild(input_nips input_nhid input_nops)
```

**C implementation:** [Tinn.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-112)

Source: [Tinn.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-32) · [LMX adapter: ml.lm2:7678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7678)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:32 (tinn: xtbuild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-32) · [LMX adapter: ml.lm2:7678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7678)


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |

```c
void xtfree ( Tinn )
```

**Native result:** `void`.

**Call shape [`xtfree`](../ml.lm2#L7663):**

```lm2
ml\tinn\xtfree(input_arg1)
```

**C implementation:** [Tinn.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-161)

Source: [Tinn.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-38) · [LMX adapter: ml.lm2:7659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7659)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:38 (tinn: xtfree)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-38) · [LMX adapter: ml.lm2:7659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7659)


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `Tinn`.

```c
Tinn xtload ( const char * path )
```

**Native result:** `Tinn`.

**Call shape [`xtload`](../ml.lm2#L7673):**

```lm2
ml\tinn\xtload(input_path)
```

**C implementation:** [Tinn.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-143)

Source: [Tinn.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-36) · [LMX adapter: ml.lm2:7668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7668)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:36 (tinn: xtload)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-36) · [LMX adapter: ml.lm2:7668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7668)


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |
| `in` | `const: @float` | Input feature array for one sample. † |

**LMX result type:** `@float`.

```c
float * xtpredict ( Tinn , const float * in )
```

**Native result:** `float *`.

**Call shape [`xtpredict`](../ml.lm2#L7708):**

```lm2
ml\tinn\xtpredict(input_arg1 input_in)
```

**C implementation:** [Tinn.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-97)

Source: [Tinn.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-28) · [LMX adapter: ml.lm2:7701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7701)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:28 (tinn: xtpredict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-28) · [LMX adapter: ml.lm2:7701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7701)

<a id="scenario-more_science_two_stage_sigmoid"></a>
**Two successive sigmoid neurons**

A Tinn network has one input, one hidden neuron, and one output. Set weights 0.5 and 2, and biases 0 and −1; each neuron applies the sigmoid 1/(1+exp(−x)).

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/ml.lm2"
include: "../bindings/math.lm2"

TwoStageSigmoid:
    return: int
    run:
        ml\tinn\Tinn: net := ml\xtbuild(1 1 1)
        Standard\assert(net\w != 0 && net\b != 0 && net\h != 0 && net\o != 0)
        net\w[0] := 0.5
        net\x[0] := 2
        net\b[0] := 0
        net\b[1] := -1
        [1]float: input := [2]
        const: @float: out := ml\xtpredict(net @input[0])
        double:
            hidden := 1 / (1 + math.exp(-1.0))
            expected := 1 / (1 + math.exp(-(2 * hidden - 1)))
        Standard\assert(math.fabs(net\h[0] - hidden) < 1e-6)
        Standard\assert(math.fabs(out[0] - expected) < 1e-6)
        ml\xtfree(net)
        Standard\puts("hidden = 0.731059; output = 0.613516")
        return: 0
```

Input 2 gives a hidden value of about 0.731059 and output 0.613516. An independent formula checks both values within 10⁻⁶.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_two_stage_sigmoid.lm3&lang=en&ref=main#line-1)


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

Prints an array of floats. Useful for printing predictions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `const: @float` | Float array whose entries are printed. † |
| `size` | `const: int` | Number of float entries to print. † |

```c
void xtprint ( const float * arr , const int size )
```

**Native result:** `void`.

**Call shape [`xtprint`](../ml.lm2#L7735):**

```lm2
ml\tinn\xtprint(input_arr input_size)
```

**C implementation:** [Tinn.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-170)

Source: [Tinn.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-169) · [Tinn.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-40) · [LMX adapter: ml.lm2:7728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7728)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:40 (tinn: xtprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-40) · [LMX adapter: ml.lm2:7728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7728)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
void xtsave ( Tinn , const char * path )
```

**Native result:** `void`.

**Call shape [`xtsave`](../ml.lm2#L7696):**

```lm2
ml\tinn\xtsave(input_arg1 input_path)
```

**C implementation:** [Tinn.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-131)

Source: [Tinn.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-34) · [LMX adapter: ml.lm2:7690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7690)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:34 (tinn: xtsave)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-34) · [LMX adapter: ml.lm2:7690](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7690)


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `Tinn` | Tinn network value containing weight/bias arrays, hidden/output buffers, and layer sizes. † |
| `in` | `const: @float` | Input feature array for one sample. † |
| `tg` | `const: @float` | Target output array used to compute training error. † |
| `rate` | `float` | Learning rate scaling the training weight update. † |

**LMX result type:** `float`.

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Native result:** `float`.

**Call shape [`xttrain`](../ml.lm2#L7723):**

```lm2
ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
```

**C implementation:** [Tinn.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=en#line-104)

Source: [Tinn.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-30) · [LMX adapter: ml.lm2:7713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7713)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: Tinn.h:30 (tinn: xttrain)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.h&lang=en#line-30) · [LMX adapter: ml.lm2:7713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7713)
