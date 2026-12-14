# genann:genann — method reference

Pinned source version: `1.1.1`. License: Zlib.

<a id="example"></a>
## LMX example · `genann_act_linear`

Pass 3.25 to a neuron’s linear activation function with a live Genann network.

```lm2
LinearOutput:
    const: @ml\genann\genann: network
    return: double
    run:
        double: signal := 3.25
        return: ml\genann\genann_act_linear(network signal)
```

A linear activation passes through the input unchanged. Values above one, such as 3.25, remain intact.

[`genann_act_linear`](#method-capi_44616543c9845426)

## Practical examples

- [An independent network copy](#scenario-genann-independent-copy)
- [One learning step for a linear neuron](#scenario-genann-one-learning-step)

## Function examples

[`genann_free`](#worked-capi_beec36282fb8680b) · [`genann_read`](#worked-capi_1065de2c0e707572)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_44616543c9845426"></a>
## `genann_act_linear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_linear ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_linear`](../ml.lm2#L318):**

```lm2
ml\genann\genann_act_linear(input_ann input_a)
```

**C implementation:** [genann.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-88)

Source: [genann.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-101) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:101 (genann: genann_act_linear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-101) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)


<a id="method-capi_2d8e8e01ac4b3902"></a>
## `genann_act_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_relu ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_relu`](../ml.lm2#L324):**

```lm2
ml\genann\genann_act_relu(input_ann input_a)
```

**C implementation:** [genann.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-100)

Source: [genann.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-103) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: genann.h:103 (genann: genann_act_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-103) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)


<a id="method-capi_4d937a0997541b3b"></a>
## `genann_act_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_sigmoid ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_sigmoid`](../ml.lm2#L330):**

```lm2
ml\genann\genann_act_sigmoid(input_ann input_a)
```

**C implementation:** [genann.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-58)

Source: [genann.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-98) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:98 (genann: genann_act_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-98) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)


<a id="method-capi_bb1da0ca84abfe93"></a>
## `genann_act_sigmoid_cached`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_sigmoid_cached ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_sigmoid_cached`](../ml.lm2#L336):**

```lm2
ml\genann\genann_act_sigmoid_cached(input_ann input_a)
```

**C implementation:** [genann.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-74)

Source: [genann.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-99) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:99 (genann: genann_act_sigmoid_cached)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-99) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)


<a id="method-capi_6160f40b0554ee01"></a>
## `genann_act_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_tanh ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_tanh`](../ml.lm2#L342):**

```lm2
ml\genann\genann_act_tanh(input_ann input_a)
```

**C implementation:** [genann.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-96)

Source: [genann.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-102) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:102 (genann: genann_act_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-102) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)


<a id="method-capi_e22b8ec1b9ecb5b1"></a>
## `genann_act_threshold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_threshold ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_threshold`](../ml.lm2#L348):**

```lm2
ml\genann\genann_act_threshold(input_ann input_a)
```

**C implementation:** [genann.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-92)

Source: [genann.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-100) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:100 (genann: genann_act_threshold)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-100) · [LMX adapter: ml.lm2:311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-311)


<a id="method-capi_2abeb2ab6b304ac7"></a>
## `genann_copy`

Returns a new copy of ann.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

**LMX result type:** `@genann`.

```c
genann * genann_copy ( genann const * ann )
```

**Native result:** `genann *`.

**Call shape [`genann_copy`](../ml.lm2#L435):**

```lm2
ml\genann\genann_copy(input_ann)
```

**C implementation:** [genann.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-181)

Source: [genann.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-82) · [LMX adapter: ml.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-429) · [genann.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-83) · [LMX adapter: ml.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-429)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:83 (genann: genann_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-83) · [LMX adapter: ml.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-429)

<a id="scenario-genann-independent-copy"></a>
**An independent network copy**

A network with no hidden layers computes y=2x+1. Select linear activation, input weight 2, and bias weight −1, because genann multiplies that weight by −1. Copy the network and change only the copy’s input weight to 3. Evaluate both at x=3.

```lm3
include: "../bindings/ml.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/genann.lm2"

GenannIndependentCopy:
    return: int
    run:
        @ml\genann\genann: original := ml\genann_init(1 0 0 1)
        Standard\assert(original != 0)
        GenannNative\useLinearOutput(original)
        original\weight[0] := -1.0
        original\weight[1] := 2.0
        @ml\genann\genann: copied := ml\genann_copy(original)
        Standard\assert(copied != 0)
        Standard\assert(copied\weight != original\weight)
        copied\weight[1] := 3.0
        [1]double: input := [3.0]
        const: @double: originalResult := ml\genann_run(original @input[0])
        double: first := originalResult[0]
        const: @double: copiedResult := ml\genann_run(copied @input[0])
        double: second := copiedResult[0]
        Standard\assert(first = 7.0)
        Standard\assert(second = 10.0)
        Standard\assert(original\weight[1] = 2.0)
        ml\genann_free(copied)
        ml\genann_free(original)
        Standard\puts("original = 7; independent copy = 10")
        return: 0
```

The original returns 7 and the copy returns 10. Modifying the copy leaves the original weights unchanged; free the two networks separately.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-independent-copy.lm3&lang=en&ref=main#line-1)


<a id="method-capi_beec36282fb8680b"></a>
## `genann_free`

Frees the memory used by an ann.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

```c
void genann_free ( genann * ann )
```

**Native result:** `void`.

**Call shape [`genann_free`](../ml.lm2#L418):**

```lm2
ml\genann\genann_free(input_ann)
```

<a id="worked-capi_beec36282fb8680b"></a>
**LMX example · `genann_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    ml\genann\genann_free(ann)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `genann_free`.

**C implementation:** [genann.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-207)

Source: [genann.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-85) · [LMX adapter: ml.lm2:413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413) · [genann.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-86) · [LMX adapter: ml.lm2:413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:86 (genann: genann_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-86) · [LMX adapter: ml.lm2:413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)


<a id="method-capi_43af6dcbdac5233e"></a>
## `genann_init`

Creates and returns a new ann.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inputs` | `int` | Number of input features. † |
| `hidden_layers` | `int` | Number of hidden layers. † |
| `hidden` | `int` | Number of neurons in each hidden layer. † |
| `outputs` | `int` | Number of output neurons. † |

**LMX result type:** `@genann`.

```c
genann * genann_init ( int inputs , int hidden_layers , int hidden , int outputs )
```

**Native result:** `genann *`.

**Call shape [`genann_init`](../ml.lm2#L306):**

```lm2
ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
```

**C implementation:** [genann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-104)

Source: [genann.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-73) · [LMX adapter: ml.lm2:297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-297) · [genann.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-74) · [LMX adapter: ml.lm2:297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-297)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:74 (genann: genann_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-74) · [LMX adapter: ml.lm2:297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-297)


<a id="method-capi_8a2901250e3e59f5"></a>
## `genann_init_sigmoid_lookup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

```c
void genann_init_sigmoid_lookup ( const genann * ann )
```

**Native result:** `void`.

**Call shape [`genann_init_sigmoid_lookup`](../ml.lm2#L408):**

```lm2
ml\genann\genann_init_sigmoid_lookup(input_ann)
```

**C implementation:** [genann.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-64)

Source: [genann.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-97) · [LMX adapter: ml.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-404)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:97 (genann: genann_init_sigmoid_lookup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-97) · [LMX adapter: ml.lm2:404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-404)


<a id="method-capi_2b9e20c496f495a8"></a>
## `genann_randomize`

Sets weights randomly. Called by init.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

```c
void genann_randomize ( genann * ann )
```

**Native result:** `void`.

**Call shape [`genann_randomize`](../ml.lm2#L424):**

```lm2
ml\genann\genann_randomize(input_ann)
```

**C implementation:** [genann.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-197)

Source: [genann.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-79) · [LMX adapter: ml.lm2:413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413) · [genann.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-80) · [LMX adapter: ml.lm2:413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:80 (genann: genann_randomize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-80) · [LMX adapter: ml.lm2:413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-413)


<a id="method-capi_1065de2c0e707572"></a>
## `genann_read`

Creates ANN from file saved with genann_write.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `@genann`.

```c
genann * genann_read ( FILE * in )
```

**Native result:** `genann *`.

**Call shape [`genann_read`](../ml.lm2#L399):**

```lm2
ml\genann\genann_read(input_in)
```

<a id="worked-capi_1065de2c0e707572"></a>
**LMX example · `genann_read`**

Save the address returned by `genann_read` and check it before accessing the data.

```lm2
@ml\genann\genann: address := ml\genann\genann_read(in)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [genann.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-151)

Source: [genann.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-76) · [LMX adapter: ml.lm2:393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-393) · [genann.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-77) · [LMX adapter: ml.lm2:393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-393)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:77 (genann: genann_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-77) · [LMX adapter: ml.lm2:393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-393)


<a id="method-capi_572c79736224574c"></a>
## `genann_run`

Runs the feedforward algorithm to calculate the ann's output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `inputs` | `const: @double` | Input feature vector for a single network evaluation or training step. † |

**LMX result type:** `const: @double`.

```c
double const * genann_run ( genann const * ann , double const * inputs )
```

**Native result:** `double const *`.

**Call shape [`genann_run`](../ml.lm2#L361):**

```lm2
ml\genann\genann_run(input_ann input_inputs)
```

**C implementation:** [genann.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-213)

Source: [genann.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-88) · [LMX adapter: ml.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-353) · [genann.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-89) · [LMX adapter: ml.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-353)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:89 (genann: genann_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-89) · [LMX adapter: ml.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-353)


<a id="method-capi_eccad1895adfca02"></a>
## `genann_train`

Does a single backprop update.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `inputs` | `const: @double` | Input feature vector for a single network evaluation or training step. † |
| `desired_outputs` | `const: @double` | Desired output value for each output neuron. † |
| `learning_rate` | `double` | Step size scaling weight updates during backpropagation. † |

```c
void genann_train ( genann const * ann , double const * inputs , double const * desired_outputs , double learning_rate )
```

**Native result:** `void`.

**Call shape [`genann_train`](../ml.lm2#L376):**

```lm2
ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
```

**C implementation:** [genann.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-291)

Source: [genann.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-91) · [LMX adapter: ml.lm2:366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-366) · [genann.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-92) · [LMX adapter: ml.lm2:366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-366)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:92 (genann: genann_train)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-92) · [LMX adapter: ml.lm2:366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-366)

<a id="scenario-genann-one-learning-step"></a>
**One learning step for a linear neuron**

Create a neuron with one input, one output, and no hidden layers. Linear activation returns the weighted sum unchanged. Start with zero weights and train once on x=2, y=4 with learning rate 0.1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/ml.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/genann.lm2"

GenannOneLearningStep:
    return: int
    run:
        @ml\genann\genann: network := ml\genann_init(1 0 0 1)
        Standard\assert(network != 0)
        GenannNative\useLinearOutput(network)
        network\weight[0] := 0.0
        network\weight[1] := 0.0
        [1]double:
            input := [2.0]
            desired := [4.0]
        @double: prediction := ml\genann_run(network @input[0])
        double: before := prediction[0]
        ml\genann_train(network @input[0] @desired[0] 0.1)
        prediction := ml\genann_run(network @input[0])
        double: after := prediction[0]
        Standard\assert(before = 0.0)
        Standard\assert(math.fabs(after - 2.0) < 1e-12)
        Standard\assert(math.fabs(desired[0] - after) < math.fabs(desired[0] - before))
        ml\genann_free(network)
        Standard\puts("prediction: 0 -> 2; absolute error: 4 -> 2")
        return: 0
```

The output changes from 0 to 2 after one update, reducing absolute error from 4 to 2. Explicit weights make the result independent of random initialization; the network is freed after checking.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fgenann-one-learning-step.lm3&lang=en&ref=main#line-1)


<a id="method-capi_00abdf2bd40c96b0"></a>
## `genann_write`

Saves the ann.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `const: @genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `out` | `@FILE` | C file stream used by the operation. † |

```c
void genann_write ( genann const * ann , FILE * out )
```

**Native result:** `void`.

**Call shape [`genann_write`](../ml.lm2#L388):**

```lm2
ml\genann\genann_write(input_ann input_out)
```

**C implementation:** [genann.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-408)

Source: [genann.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-94) · [LMX adapter: ml.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-381) · [genann.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-95) · [LMX adapter: ml.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-381)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: genann.h:95 (genann: genann_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.h&lang=en#line-95) · [LMX adapter: ml.lm2:381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-381)
