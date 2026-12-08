# genann:genann — method reference

Pinned source version: `1.1.1`. License: Zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_44616543c9845426"></a>
## `genann_act_linear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_linear ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_linear`](../ml.lm2#L324):**

```lm2
ml\genann\genann_act_linear(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-88)

Source: [genann.h:101](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_linear](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)


<a id="method-capi_2d8e8e01ac4b3902"></a>
## `genann_act_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_relu ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_relu`](../ml.lm2#L330):**

```lm2
ml\genann\genann_act_relu(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-100)

Source: [genann.h:103](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: genann: genann_act_relu](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)


<a id="method-capi_4d937a0997541b3b"></a>
## `genann_act_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_sigmoid ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_sigmoid`](../ml.lm2#L336):**

```lm2
ml\genann\genann_act_sigmoid(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-58)

Source: [genann.h:98](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_sigmoid](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)


<a id="method-capi_bb1da0ca84abfe93"></a>
## `genann_act_sigmoid_cached`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_sigmoid_cached ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_sigmoid_cached`](../ml.lm2#L342):**

```lm2
ml\genann\genann_act_sigmoid_cached(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-74)

Source: [genann.h:99](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_sigmoid_cached](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)


<a id="method-capi_6160f40b0554ee01"></a>
## `genann_act_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_tanh ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_tanh`](../ml.lm2#L348):**

```lm2
ml\genann\genann_act_tanh(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-96)

Source: [genann.h:102](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_tanh](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)


<a id="method-capi_e22b8ec1b9ecb5b1"></a>
## `genann_act_threshold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `a` | `double` | Scalar pre-activation value transformed by the selected activation function. † |

**LMX result type:** `double`.

```c
double genann_act_threshold ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_threshold`](../ml.lm2#L354):**

```lm2
ml\genann\genann_act_threshold(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-92)

Source: [genann.h:100](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_act_threshold](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)


<a id="method-capi_2abeb2ab6b304ac7"></a>
## `genann_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann_const` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

**LMX result type:** `@genann`.

```c
genann * genann_copy ( genann const * ann )
```

Returns a new copy of ann.

**Native result:** `genann *`.

**Call shape [`genann_copy`](../ml.lm2#L442):**

```lm2
ml\genann\genann_copy(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-181)

Source: [genann.h:82](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L82) · [genann.h:83](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_copy](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)


<a id="method-capi_beec36282fb8680b"></a>
## `genann_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

```c
void genann_free ( genann * ann )
```

Frees the memory used by an ann.

**Native result:** `void`.

**Call shape [`genann_free`](../ml.lm2#L425):**

```lm2
ml\genann\genann_free(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-207)

Source: [genann.h:85](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L85) · [genann.h:86](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_free](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)


<a id="method-capi_43af6dcbdac5233e"></a>
## `genann_init`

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

Creates and returns a new ann.

**Native result:** `genann *`.

**Call shape [`genann_init`](../ml.lm2#L312):**

```lm2
ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-104)

Source: [genann.h:73](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L73) · [genann.h:74](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_init](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)


<a id="method-capi_8a2901250e3e59f5"></a>
## `genann_init_sigmoid_lookup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@const_genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

```c
void genann_init_sigmoid_lookup ( const genann * ann )
```

**Native result:** `void`.

**Call shape [`genann_init_sigmoid_lookup`](../ml.lm2#L415):**

```lm2
ml\genann\genann_init_sigmoid_lookup(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-64)

Source: [genann.h:97](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_init_sigmoid_lookup](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)


<a id="method-capi_2b9e20c496f495a8"></a>
## `genann_randomize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann` | Feed-forward neural network containing its layer sizes, weights and activation state. † |

```c
void genann_randomize ( genann * ann )
```

Sets weights randomly. Called by init.

**Native result:** `void`.

**Call shape [`genann_randomize`](../ml.lm2#L431):**

```lm2
ml\genann\genann_randomize(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-197)

Source: [genann.h:79](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L79) · [genann.h:80](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_randomize](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)


<a id="method-capi_1065de2c0e707572"></a>
## `genann_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `@genann`.

```c
genann * genann_read ( FILE * in )
```

Creates ANN from file saved with genann_write.

**Native result:** `genann *`.

**Call shape [`genann_read`](../ml.lm2#L406):**

```lm2
ml\genann\genann_read(input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-151)

Source: [genann.h:76](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L76) · [genann.h:77](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_read](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)


<a id="method-capi_572c79736224574c"></a>
## `genann_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann_const` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `inputs` | `const_double_ptr` | Input feature vector for a single network evaluation or training step. † |

**LMX result type:** `const_double_ptr`.

```c
double const * genann_run ( genann const * ann , double const * inputs )
```

Runs the feedforward algorithm to calculate the ann's output.

**Native result:** `double const *`.

**Call shape [`genann_run`](../ml.lm2#L367):**

```lm2
ml\genann\genann_run(input_ann input_inputs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-213)

Source: [genann.h:88](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L88) · [genann.h:89](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_run](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)


<a id="method-capi_eccad1895adfca02"></a>
## `genann_train`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann_const` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `inputs` | `const_double_ptr` | Input feature vector for a single network evaluation or training step. † |
| `desired_outputs` | `const_double_ptr` | Desired output value for each output neuron. † |
| `learning_rate` | `double` | Step size scaling weight updates during backpropagation. † |

```c
void genann_train ( genann const * ann , double const * inputs , double const * desired_outputs , double learning_rate )
```

Does a single backprop update.

**Native result:** `void`.

**Call shape [`genann_train`](../ml.lm2#L383):**

```lm2
ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-291)

Source: [genann.h:91](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L91) · [genann.h:92](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Backpropagation](https://en.wikipedia.org/wiki/Backpropagation) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_train](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)


<a id="method-capi_00abdf2bd40c96b0"></a>
## `genann_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@genann_const` | Feed-forward neural network containing its layer sizes, weights and activation state. † |
| `out` | `@FILE` | C file stream used by the operation. † |

```c
void genann_write ( genann const * ann , FILE * out )
```

Saves the ann.

**Native result:** `void`.

**Call shape [`genann_write`](../ml.lm2#L395):**

```lm2
ml\genann\genann_write(input_ann input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [genann.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgenann%2Fgenann.c&lang=en#line-408)

Source: [genann.h:94](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L94) · [genann.h:95](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: genann: genann_write](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)
