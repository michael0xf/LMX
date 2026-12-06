# micro_mlp:afan_neural_network — method reference

Pinned source version: `pinned snapshot 2024-07-05`. License: NOASSERTION.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_4740df7b22b29d1d"></a>
## `activation_function`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `func` | `ActivationFunction` | Parameter of the source C declaration. |

```c
double activation_function ( double x , ActivationFunction func )
```

**Native result:** `double`.

**Call shape:**

```lm2
ml\afan_neural_network\activation_function(x := input_x; func := input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:52](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L52)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2e329ad92dbc0d2c"></a>
## `activation_function_derivative`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `double` | Parameter of the source C declaration. |
| `func` | `ActivationFunction` | Parameter of the source C declaration. |

```c
double activation_function_derivative ( double x , ActivationFunction func )
```

**Native result:** `double`.

**Call shape:**

```lm2
ml\afan_neural_network\activation_function_derivative(x := input_x; func := input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:53](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e56fc63f281e8470"></a>
## `backward_propagation`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `network` | `NeuralNetwork *` | Parameter of the source C declaration. |
| `expected_output` | `double *` | Parameter of the source C declaration. |
| `learning_rate` | `double` | Parameter of the source C declaration. |

```c
void backward_propagation ( NeuralNetwork * network , double * expected_output , double learning_rate )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\afan_neural_network\backward_propagation(network := input_network; expected_output := input_expected_output; learning_rate := input_learning_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:51](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L51)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c55981e6d1e00d43"></a>
## `compute_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output` | `double` | Parameter of the source C declaration. |
| `expected_output` | `double` | Parameter of the source C declaration. |

```c
double compute_error ( double output , double expected_output )
```

**Native result:** `double`.

**LMX example:**

```lm2
ml\afan_neural_network\compute_error(3.0; 1.0)
```

Source-grounded example from the component help. Expected result: 2.0. Execution: NOT_RUN.

**Call shape:**

```lm2
ml\afan_neural_network\compute_error(output := input_output; expected_output := input_expected_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:56](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c5c719b086d7fe8"></a>
## `compute_loss`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output` | `double *` | Parameter of the source C declaration. |
| `expected_output` | `double *` | Parameter of the source C declaration. |
| `length` | `int` | Parameter of the source C declaration. |
| `loss_function` | `LossFunction` | Parameter of the source C declaration. |

```c
double compute_loss ( double * output , double * expected_output , int length , LossFunction loss_function )
```

**Native result:** `double`.

**Call shape:**

```lm2
ml\afan_neural_network\compute_loss(output := input_output; expected_output := input_expected_output; length := input_length; loss_function := input_loss_function)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:54](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abaccd0c59cda47f"></a>
## `compute_loss_derivative`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `output` | `double` | Parameter of the source C declaration. |
| `expected_output` | `double` | Parameter of the source C declaration. |
| `loss_function` | `LossFunction` | Parameter of the source C declaration. |

```c
double compute_loss_derivative ( double output , double expected_output , LossFunction loss_function )
```

**Native result:** `double`.

**Call shape:**

```lm2
ml\afan_neural_network\compute_loss_derivative(output := input_output; expected_output := input_expected_output; loss_function := input_loss_function)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:55](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f72c89f5c15a80d2"></a>
## `create_network`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `num_layers` | `int` | Parameter of the source C declaration. |
| `neurons_per_layer` | `const int *` | Parameter of the source C declaration. |
| `activation` | `ActivationFunction` | Parameter of the source C declaration. |
| `lossFunction` | `LossFunction` | Parameter of the source C declaration. |

```c
NeuralNetwork * create_network ( int num_layers , const int * neurons_per_layer , ActivationFunction activation , LossFunction lossFunction )
```

Created by afan on 2024/7/6.

**Native result:** `NeuralNetwork *`.

**Call shape:**

```lm2
ml\afan_neural_network\create_network(num_layers := input_num_layers; neurons_per_layer := input_neurons_per_layer; activation := input_activation; lossFunction := input_lossFunction)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.c:1](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.c#L1) · [neural_network.h:47](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L47)


<a id="method-capi_ed0faad8871e1ca0"></a>
## `forward_propagation`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `network` | `NeuralNetwork *` | Parameter of the source C declaration. |
| `input` | `const double *` | Parameter of the source C declaration. |

```c
void forward_propagation ( NeuralNetwork * network , const double * input )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\afan_neural_network\forward_propagation(network := input_network; input := input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:50](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8c0c1b569cb694b"></a>
## `free_network`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `network` | `NeuralNetwork *` | Parameter of the source C declaration. |

```c
void free_network ( NeuralNetwork * network )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\afan_neural_network\free_network(network := input_network)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:48](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a8dea120ad65df6"></a>
## `initialize_weights`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `network` | `NeuralNetwork *` | Parameter of the source C declaration. |
| `min` | `double` | Parameter of the source C declaration. |
| `max` | `double` | Parameter of the source C declaration. |

```c
void initialize_weights ( NeuralNetwork * network , double min , double max )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\afan_neural_network\initialize_weights(network := input_network; min := input_min; max := input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:49](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6dd628d2b2abb103"></a>
## `load_network`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
NeuralNetwork * load_network ( const char * filename )
```

**Native result:** `NeuralNetwork *`.

**Call shape:**

```lm2
ml\afan_neural_network\load_network(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:58](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L58)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f698e816fb4822c1"></a>
## `save_network`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `network` | `NeuralNetwork *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
void save_network ( NeuralNetwork * network , const char * filename )
```

**Native result:** `void`.

**Call shape:**

```lm2
ml\afan_neural_network\save_network(network := input_network; filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [neural_network.h:57](https://github.com/afan0918/Neural-Network/blob/739c9f472c672ca15efc10ad5f472b2a42e7a4f0/neural_network.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
