# genann:genann — method reference

Pinned source version: `1.1.1`. License: Zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_44616543c9845426"></a>
## `genann_act_linear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |
| `a` | `double` | — |

```c
double genann_act_linear ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_linear`](../ml.lm2#L305):**

```lm2
ml\genann\genann_act_linear(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:101](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2d8e8e01ac4b3902"></a>
## `genann_act_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |
| `a` | `double` | — |

```c
double genann_act_relu ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_relu`](../ml.lm2#L311):**

```lm2
ml\genann\genann_act_relu(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:103](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4d937a0997541b3b"></a>
## `genann_act_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |
| `a` | `double` | — |

```c
double genann_act_sigmoid ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_sigmoid`](../ml.lm2#L317):**

```lm2
ml\genann\genann_act_sigmoid(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:98](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb1da0ca84abfe93"></a>
## `genann_act_sigmoid_cached`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |
| `a` | `double` | — |

```c
double genann_act_sigmoid_cached ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_sigmoid_cached`](../ml.lm2#L323):**

```lm2
ml\genann\genann_act_sigmoid_cached(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:99](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6160f40b0554ee01"></a>
## `genann_act_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |
| `a` | `double` | — |

```c
double genann_act_tanh ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_tanh`](../ml.lm2#L329):**

```lm2
ml\genann\genann_act_tanh(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:102](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e22b8ec1b9ecb5b1"></a>
## `genann_act_threshold`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |
| `a` | `double` | — |

```c
double genann_act_threshold ( const genann * ann , double a )
```

**Native result:** `double`.

**Call shape [`genann_act_threshold`](../ml.lm2#L335):**

```lm2
ml\genann\genann_act_threshold(input_ann input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:100](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2abeb2ab6b304ac7"></a>
## `genann_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_genann_const_bf7652e51e` | — |

```c
genann * genann_copy ( genann const * ann )
```

Returns a new copy of ann.

**Native result:** `genann *`.

**Call shape [`genann_copy`](../ml.lm2#L226):**

```lm2
ml\genann\genann_copy(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:82](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L82) · [genann.h:83](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L83)


<a id="method-capi_beec36282fb8680b"></a>
## `genann_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@c.genann` | — |

```c
void genann_free ( genann * ann )
```

Frees the memory used by an ann.

**Native result:** `void`.

**Call shape [`genann_free`](../ml.lm2#L356):**

```lm2
ml\genann\genann_free(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:85](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L85) · [genann.h:86](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L86)


<a id="method-capi_43af6dcbdac5233e"></a>
## `genann_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inputs` | `int` | — |
| `hidden_layers` | `int` | — |
| `hidden` | `int` | — |
| `outputs` | `int` | — |

```c
genann * genann_init ( int inputs , int hidden_layers , int hidden , int outputs )
```

Creates and returns a new ann.

**Native result:** `genann *`.

**Call shape [`genann_init`](../ml.lm2#L252):**

```lm2
ml\genann\genann_init(input_inputs input_hidden_layers input_hidden input_outputs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:73](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L73) · [genann.h:74](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L74)


<a id="method-capi_8a2901250e3e59f5"></a>
## `genann_init_sigmoid_lookup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_readonly_genann_5be5289624` | — |

```c
void genann_init_sigmoid_lookup ( const genann * ann )
```

**Native result:** `void`.

**Call shape [`genann_init_sigmoid_lookup`](../ml.lm2#L235):**

```lm2
ml\genann\genann_init_sigmoid_lookup(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:97](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2b9e20c496f495a8"></a>
## `genann_randomize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `@c.genann` | — |

```c
void genann_randomize ( genann * ann )
```

Sets weights randomly. Called by init.

**Native result:** `void`.

**Call shape [`genann_randomize`](../ml.lm2#L362):**

```lm2
ml\genann\genann_randomize(input_ann)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:79](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L79) · [genann.h:80](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L80)


<a id="method-capi_1065de2c0e707572"></a>
## `genann_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@c.FILE` | — |

```c
genann * genann_read ( FILE * in )
```

Creates ANN from file saved with genann_write.

**Native result:** `genann *`.

**Call shape [`genann_read`](../ml.lm2#L346):**

```lm2
ml\genann\genann_read(input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:76](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L76) · [genann.h:77](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L77)


<a id="method-capi_572c79736224574c"></a>
## `genann_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_genann_const_bf7652e51e` | — |
| `inputs` | `c.lmx_genann_genann_double_const_59f2c3b79a` | — |

```c
double const * genann_run ( genann const * ann , double const * inputs )
```

Runs the feedforward algorithm to calculate the ann's output.

**Native result:** `double const *`.

**Call shape [`genann_run`](../ml.lm2#L265):**

```lm2
ml\genann\genann_run(input_ann input_inputs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:88](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L88) · [genann.h:89](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L89)


<a id="method-capi_eccad1895adfca02"></a>
## `genann_train`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_genann_const_bf7652e51e` | — |
| `inputs` | `c.lmx_genann_genann_double_const_59f2c3b79a` | — |
| `desired_outputs` | `c.lmx_genann_genann_double_const_59f2c3b79a` | — |
| `learning_rate` | `double` | — |

```c
void genann_train ( genann const * ann , double const * inputs , double const * desired_outputs , double learning_rate )
```

Does a single backprop update.

**Native result:** `void`.

**Call shape [`genann_train`](../ml.lm2#L281):**

```lm2
ml\genann\genann_train(input_ann input_inputs input_desired_outputs input_learning_rate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:91](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L91) · [genann.h:92](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L92)


<a id="method-capi_00abdf2bd40c96b0"></a>
## `genann_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ann` | `c.lmx_genann_genann_genann_const_bf7652e51e` | — |
| `out` | `@c.FILE` | — |

```c
void genann_write ( genann const * ann , FILE * out )
```

Saves the ann.

**Native result:** `void`.

**Call shape [`genann_write`](../ml.lm2#L293):**

```lm2
ml\genann\genann_write(input_ann input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [genann.h:94](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L94) · [genann.h:95](https://github.com/codeplea/genann/blob/cd0f1b67ea8042bb3fe7678fcf9855a7a44b7cdc/genann.h#L95)
