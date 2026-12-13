# micro_mlp:afan_neural_network — method reference

Pinned source version: `pinned snapshot 2024-07-05`. License: NOASSERTION.

<a id="example"></a>
## LMX example · `compute_error`

A network predicted 3 when the expected output was 1. Measure the loss as half the squared difference.

```lm2
PredictionLoss:
    return: double
    run:
        double: prediction := 3.0
        double: target := 1.0
        return: ml\afan_neural_network\compute_error(prediction target)
```

The difference is 2 and half its square is also 2. An exact prediction would give zero loss.

[`compute_error`](#method-capi_c55981e6d1e00d43)

## Practical examples

- [A neuron with an explicit weight and bias](#scenario-more_science_linear_neuron)

## Function examples

[`compute_loss_derivative`](#worked-capi_abaccd0c59cda47f) · [`load_network`](#worked-capi_6dd628d2b2abb103)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4740df7b22b29d1d"></a>
## `activation_function`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Scalar pre-activation value to transform. † |
| `func` | `ActivationFunction` | Activation enum selecting ReLU, sigmoid, tanh, linear, or leaky ReLU behavior. † |

**LMX result type:** `double`.

```c
double activation_function ( double x , ActivationFunction func )
```

**Native result:** `double`.

**Call shape [`activation_function`](../ml.lm2#L72):**

```lm2
ml\afan_neural_network\activation_function(input_x input_func)
```

**C implementation:** [neural_network.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-65)

Source: [neural_network.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-52) · [LMX adapter: ml.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-65)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_2e329ad92dbc0d2c"></a>
## `activation_function_derivative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | Activation output used by the sigmoid/tanh derivative formulas; rectifiers use its sign. † |
| `func` | `ActivationFunction` | Activation enum selecting ReLU, sigmoid, tanh, linear, or leaky ReLU behavior. † |

**LMX result type:** `double`.

```c
double activation_function_derivative ( double x , ActivationFunction func )
```

**Native result:** `double`.

**Call shape [`activation_function_derivative`](../ml.lm2#L78):**

```lm2
ml\afan_neural_network\activation_function_derivative(input_x input_func)
```

**C implementation:** [neural_network.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-82)

Source: [neural_network.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-53) · [LMX adapter: ml.lm2:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-65)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_e56fc63f281e8470"></a>
## `backward_propagation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |
| `expected_output` | `@double` | Target value for each network output, compared with the predicted values. † |
| `learning_rate` | `double` | Step size used to update weights and biases from the backward gradients. † |

```c
void backward_propagation ( NeuralNetwork * network , double * expected_output , double learning_rate )
```

**Native result:** `void`.

**Call shape [`backward_propagation`](../ml.lm2#L162):**

```lm2
ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
```

**C implementation:** [neural_network.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-160)

Source: [neural_network.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-51) · [LMX adapter: ml.lm2:153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-153)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_c55981e6d1e00d43"></a>
## `compute_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `double` | Predicted output value whose discrepancy or loss derivative is evaluated. † |
| `expected_output` | `double` | Target value corresponding to the predicted scalar output. † |

**LMX result type:** `double`.

```c
double compute_error ( double output , double expected_output )
```

**Native result:** `double`.

**LMX example:**

```lm2
ml\afan_neural_network\compute_error(3.0 1.0)
```

Expected result — `2.0`.

**Call shape [`compute_error`](../ml.lm2#L60):**

```lm2
ml\afan_neural_network\compute_error(input_output input_expected_output)
```

**C implementation:** [neural_network.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-141)

Source: [neural_network.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-56) · [LMX adapter: ml.lm2:53](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_4c5c719b086d7fe8"></a>
## `compute_loss`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `@double` | Predicted network outputs compared with the target values when computing the loss. † |
| `expected_output` | `@double` | Target value for each network output, compared with the predicted values. † |
| `length` | `int` | Number of predicted/target value pairs included in the loss. † |
| `loss_function` | `LossFunction` | Loss enum selecting MSE, cross-entropy, binary cross-entropy, or absolute error. † |

**LMX result type:** `double`.

```c
double compute_loss ( double * output , double * expected_output , int length , LossFunction loss_function )
```

**Native result:** `double`.

**Call shape [`compute_loss`](../ml.lm2#L178):**

```lm2
ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
```

**C implementation:** [neural_network.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-99)

Source: [neural_network.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-54) · [LMX adapter: ml.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-167) · [neural_network.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-99)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_abaccd0c59cda47f"></a>
## `compute_loss_derivative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `double` | Predicted output value whose discrepancy or loss derivative is evaluated. † |
| `expected_output` | `double` | Target value corresponding to the predicted scalar output. † |
| `loss_function` | `LossFunction` | Loss enum selecting MSE, cross-entropy, binary cross-entropy, or absolute error. † |

**LMX result type:** `double`.

```c
double compute_loss_derivative ( double output , double expected_output , LossFunction loss_function )
```

**Native result:** `double`.

**Call shape [`compute_loss_derivative`](../ml.lm2#L92):**

```lm2
ml\afan_neural_network\compute_loss_derivative(input_output input_expected_output input_loss_function)
```

<a id="worked-capi_abaccd0c59cda47f"></a>
**LMX example · `compute_loss_derivative`**

Measure how far the result of `compute_loss_derivative` lies from `reference`.

```lm2
double: observed := ml\afan_neural_network\compute_loss_derivative(output expected_output loss_function)
double: difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [neural_network.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-127)

Source: [neural_network.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-55) · [LMX adapter: ml.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-83)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f72c89f5c15a80d2"></a>
## `create_network`

Created by afan on 2024/7/6.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_layers` | `int` | Total number of layers, including the input and output layers. † |
| `neurons_per_layer` | `const: @int` | Number of neurons in each of the num_layers layers. † |
| `activation` | `ActivationFunction` | Activation function selected for the network's computed neuron outputs. † |
| `lossFunction` | `LossFunction` | Loss enum selecting MSE, cross-entropy, binary cross-entropy, or absolute error. † |

**LMX result type:** `@NeuralNetwork`.

```c
NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )
```

**Native result:** `NeuralNetwork *`.

**Call shape [`create_network`](../ml.lm2#L109):**

```lm2
ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
```

**C implementation:** [neural_network.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-7)

Source: [neural_network.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-1) · [neural_network.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-47) · [LMX adapter: ml.lm2:97](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-97)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_ed0faad8871e1ca0"></a>
## `forward_propagation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |
| `input` | `const: @double` | Feature values assigned to the input-layer neuron outputs. † |

```c
void forward_propagation ( NeuralNetwork * network , const double * input )
```

**Native result:** `void`.

**Call shape [`forward_propagation`](../ml.lm2#L133):**

```lm2
ml\afan_neural_network\forward_propagation(input_network input_input)
```

**C implementation:** [neural_network.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-145)

Source: [neural_network.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-50) · [LMX adapter: ml.lm2:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-126)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)

<a id="scenario-more_science_linear_neuron"></a>
**A neuron with an explicit weight and bias**

Create input and output layers with one neuron each. With linear activation, set weight 2 and bias 1 so the network computes y=2x+1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/micro_mlp_afan_neural_network.lm2"

LinearNeuron:
    return: int
    run:
        [2]int: sizes := [1, 1]
        [1]double: input := [3]
        @ml\afan_neural_network\NeuralNetwork: net := ml\create_network(2 @sizes[0] AfanNeuralNetworkNative\linearActivation() AfanNeuralNetworkNative\meanSquaredError())
        Standard\assert(net != 0)
        net\layers[1]\neurons[0]\weights[0] := 2
        net\layers[1]\neurons[0]\bias := 1
        ml\forward_propagation(net @input[0])
        Standard\assert(net\layers[1]\neurons[0]\output = 7)
        ml\free_network(net)
        Standard\puts("linear neuron: 2 * 3 + 1 = 7")
        return: 0
```

Input 3 produces output 7. Explicit parameters remove dependence on random initialization; release the network afterward.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_neuron.lm3&lang=en&ref=main#line-1)


<a id="method-capi_c8c0c1b569cb694b"></a>
## `free_network`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |

```c
void free_network ( NeuralNetwork * network )
```

**Native result:** `void`.

**Call shape [`free_network`](../ml.lm2#L188):**

```lm2
ml\afan_neural_network\free_network(input_network)
```

**C implementation:** [neural_network.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-188)

Source: [neural_network.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-48) · [LMX adapter: ml.lm2:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-183)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_6a8dea120ad65df6"></a>
## `initialize_weights`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |
| `min` | `double` | Lower bound of random bias initialization; weight scaling is selected separately from the activation kind. † |
| `max` | `double` | Upper bound of random bias initialization; not a bound on the initialized weights. † |

```c
void initialize_weights ( NeuralNetwork * network , double min , double max )
```

**Native result:** `void`.

**Call shape [`initialize_weights`](../ml.lm2#L148):**

```lm2
ml\afan_neural_network\initialize_weights(input_network input_min input_max)
```

**C implementation:** [neural_network.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-47)

Source: [neural_network.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-49) · [LMX adapter: ml.lm2:138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-138) · [neural_network.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_6dd628d2b2abb103"></a>
## `load_network`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@NeuralNetwork`.

```c
NeuralNetwork * load_network ( const char * filename )
```

**Native result:** `NeuralNetwork *`.

**Call shape [`load_network`](../ml.lm2#L48):**

```lm2
ml\afan_neural_network\load_network(input_filename)
```

<a id="worked-capi_6dd628d2b2abb103"></a>
**LMX example · `load_network`**

Save the address returned by `load_network` and check it before accessing the data.

```lm2
@ml\afan_neural_network\NeuralNetwork: address := ml\afan_neural_network\load_network(filename)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [neural_network.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-231)

Source: [neural_network.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-58) · [LMX adapter: ml.lm2:43](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f698e816fb4822c1"></a>
## `save_network`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
void save_network ( NeuralNetwork * network , const char * filename )
```

**Native result:** `void`.

**Call shape [`save_network`](../ml.lm2#L121):**

```lm2
ml\afan_neural_network\save_network(input_network input_filename)
```

**C implementation:** [neural_network.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-201)

Source: [neural_network.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.h&lang=en#line-57) · [LMX adapter: ml.lm2:114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-114)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)
