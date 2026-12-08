# micro_mlp:afan_neural_network — method reference

Pinned source version: `pinned snapshot 2024-07-05`. License: NOASSERTION.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-65)

Source: [neural_network.h:52](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L52)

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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-82)

Source: [neural_network.h:53](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L53)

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

**Call shape [`backward_propagation`](../ml.lm2#L157):**

```lm2
ml\afan_neural_network\backward_propagation(input_network input_expected_output input_learning_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-160)

Source: [neural_network.h:51](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L51)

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

Source-grounded example from the component help. Expected result: 2.0. Execution: NOT_RUN.

**Call shape [`compute_error`](../ml.lm2#L60):**

```lm2
ml\afan_neural_network\compute_error(input_output input_expected_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-141)

Source: [neural_network.h:56](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L56)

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

**Call shape [`compute_loss`](../ml.lm2#L173):**

```lm2
ml\afan_neural_network\compute_loss(input_output input_expected_output input_length input_loss_function)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-99)

Source: [neural_network.h:54](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L54) · [neural_network.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L99)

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

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-127)

Source: [neural_network.h:55](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L55)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f72c89f5c15a80d2"></a>
## `create_network`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_layers` | `int` | Total number of layers, including the input and output layers. † |
| `neurons_per_layer` | `const_int_ptr` | Number of neurons in each of the num_layers layers. † |
| `activation` | `ActivationFunction` | Activation function selected for the network's computed neuron outputs. † |
| `lossFunction` | `LossFunction` | Loss enum selecting MSE, cross-entropy, binary cross-entropy, or absolute error. † |

**LMX result type:** `@NeuralNetwork`.

```c
NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )
```

Created by afan on 2024/7/6.

**Native result:** `NeuralNetwork *`.

**Call shape [`create_network`](../ml.lm2#L109):**

```lm2
ml\afan_neural_network\create_network(input_num_layers input_neurons_per_layer input_activation input_lossFunction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-7)

Source: [neural_network.c:1](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.c#L1) · [neural_network.h:47](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_ed0faad8871e1ca0"></a>
## `forward_propagation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |
| `input` | `const_double_ptr` | Feature values assigned to the input-layer neuron outputs. † |

```c
void forward_propagation ( NeuralNetwork * network , const double * input )
```

**Native result:** `void`.

**Call shape [`forward_propagation`](../ml.lm2#L131):**

```lm2
ml\afan_neural_network\forward_propagation(input_network input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-145)

Source: [neural_network.h:50](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L50)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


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

**Call shape [`free_network`](../ml.lm2#L182):**

```lm2
ml\afan_neural_network\free_network(input_network)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-188)

Source: [neural_network.h:48](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L48)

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

**Call shape [`initialize_weights`](../ml.lm2#L144):**

```lm2
ml\afan_neural_network\initialize_weights(input_network input_min input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-47)

Source: [neural_network.h:49](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L49) · [neural_network.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/afan_neural_network/neural_network.c#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_6dd628d2b2abb103"></a>
## `load_network`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@NeuralNetwork`.

```c
NeuralNetwork * load_network ( const char * filename )
```

**Native result:** `NeuralNetwork *`.

**Call shape [`load_network`](../ml.lm2#L48):**

```lm2
ml\afan_neural_network\load_network(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-231)

Source: [neural_network.h:58](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L58)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)


<a id="method-capi_f698e816fb4822c1"></a>
## `save_network`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `network` | `@NeuralNetwork` | Network containing layers of neurons, their weights/biases, outputs/deltas, and selected activation/loss functions. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

```c
void save_network ( NeuralNetwork * network , const char * filename )
```

**Native result:** `void`.

**Call shape [`save_network`](../ml.lm2#L120):**

```lm2
ml\afan_neural_network\save_network(input_network input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [neural_network.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fafan_neural_network%2Fneural_network.c&lang=en#line-201)

Source: [neural_network.h:57](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: afan_neural_network](https://github.com/afan0918/Neural-Network)
