# nnom:nnom — method reference

Pinned source version: `0.4.3 API, pinned post-release snapshot 2024-04-08`. License: Apache-2.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_57e713cb0d2363b0"></a>
## `Activation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `act` | `@nnom_activation_t` | Activation object containing its run function, tensor reference, and activation kind. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Activation ( nnom_activation_t * act )
```

Activation

**Native result:** `nnom_layer_t *`.

**Call shape [`Activation`](../ml.lm2#L6754):**

```lm2
ml\nnom\Activation(input_act)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-30)

Source: [nnom_layers.h:90](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L90) · [nnom_activation.h:73](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: Activation](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L73)


<a id="method-capi_bd3ce125abd069a8"></a>
## `Add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oshift` | `int16_t` | Bit shift used to requantize the arithmetic layer's output. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Add ( int16_t oshift )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Add`](../ml.lm2#L4308):**

```lm2
ml\nnom\Add(input_oshift)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-54)

Source: [nnom_matrix.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L55)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_96aa3375eee406f5"></a>
## `AdvReLU`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alpha` | `float` | Slope of the negative-input branch of the rectifier. † |
| `max` | `float` | Upper clipping value for the rectifier output. † |
| `threshold` | `float` | Input threshold separating the rectifier branches. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * AdvReLU ( float alpha , float max , float threshold )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`AdvReLU`](../ml.lm2#L4267):**

```lm2
ml\nnom\AdvReLU(input_alpha input_max input_threshold)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-87)

Source: [nnom_activation.h:76](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: AdvReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L76)


<a id="method-capi_f4a4d356e5c989d2"></a>
## `AvgPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * AvgPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`AvgPool`](../ml.lm2#L4502):**

```lm2
ml\nnom\AvgPool(input_k input_s input_pad_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_avgpool.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-52)

Source: [nnom_avgpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_879a6f3c3a9ac4b5"></a>
## `BaseLayer`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * BaseLayer ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`BaseLayer`](../ml.lm2#L6427):**

```lm2
ml\nnom\BaseLayer()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_baselayer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-32)

Source: [nnom_baselayer.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_cd38bc96115c1273"></a>
## `Concat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `axis` | `int8_t` | Tensor dimension along which input tensors are concatenated. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Concat ( int8_t axis )
```

concate method concate requires more than one input module. aux input will be allocated in model.merge()

**Native result:** `nnom_layer_t *`.

**Call shape [`Concat`](../ml.lm2#L4368):**

```lm2
ml\nnom\Concat(input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_concat.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-32)

Source: [nnom_concat.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_concat.c#L30) · [nnom_concat.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d1bac98886729aeb"></a>
## `Conv2D`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filters` | `uint32_t` | Number of convolution output filters/channels. † |
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `d` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |
| `w` | `@const_nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `@const_nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Conv2D ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

-- NN Constructers -- conv2d

Conv2D
multiplier of (output/input channel),
shape of kernal, shape of strides, weight struct, bias struct

**Native result:** `nnom_layer_t *`.

**Call shape [`Conv2D`](../ml.lm2#L6148):**

```lm2
ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-108)

Source: [nnom_conv2d.c:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L105) · [nnom_layers.h:105](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L105) · [nnom_conv2d.h:76](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L76)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d017fa14440f2d0e"></a>
## `Conv2DTrans`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filters` | `uint32_t` | Number of convolution output filters/channels. † |
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `d` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |
| `w` | `@const_nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `@const_nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Conv2DTrans ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

deconv2d

**Native result:** `nnom_layer_t *`.

**Call shape [`Conv2DTrans`](../ml.lm2#L6160):**

```lm2
ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d_trans.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-36)

Source: [nnom_layers.h:110](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L110) · [nnom_conv2d_trans.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L45)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_774afaf17e7441c2"></a>
## `Cropping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pad` | `nnom_border_t` | Top, bottom, left, and right extents removed from the input. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Cropping ( nnom_border_t pad )
```

Cropping layer

**Native result:** `nnom_layer_t *`.

**Call shape [`Cropping`](../ml.lm2#L6283):**

```lm2
ml\nnom\Cropping(input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_cropping.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-31)

Source: [nnom_cropping.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_cropping.c#L30) · [nnom_cropping.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L42)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_84f445aaa4dd0370"></a>
## `DW_Conv2D`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multiplier` | `uint32_t` | Number of depthwise output filters per input channel. † |
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `d` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |
| `w` | `@const_nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `@const_nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * DW_Conv2D ( uint32_t multiplier , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

depthwise_convolution

**Native result:** `nnom_layer_t *`.

**Call shape [`DW_Conv2D`](../ml.lm2#L6182):**

```lm2
ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dw_conv2d.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-40)

Source: [nnom_layers.h:114](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L114) · [nnom_dw_conv2d.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b5a683238367e985"></a>
## `Dense`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_unit` | `size_t` | Number of output units of the fully connected layer. † |
| `w` | `@const_nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `@const_nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Dense ( size_t output_unit , const nnom_weight_t * w , const nnom_bias_t * b )
```

fully connected, dense

**Native result:** `nnom_layer_t *`.

**Call shape [`Dense`](../ml.lm2#L6112):**

```lm2
ml\nnom\Dense(input_output_unit input_w input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dense.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-72)

Source: [nnom_layers.h:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L118) · [nnom_dense.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_51337c7719d132d8"></a>
## `Flatten`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Flatten ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Flatten`](../ml.lm2#L6432):**

```lm2
ml\nnom\Flatten()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_flatten.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-30)

Source: [nnom_flatten.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L40)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_52283d103261f5b5"></a>
## `GlobalAvgPool`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * GlobalAvgPool ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`GlobalAvgPool`](../ml.lm2#L6437):**

```lm2
ml\nnom\GlobalAvgPool()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_global_pool.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-72)

Source: [nnom_global_pool.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L46)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_e7bdd389c54ea719"></a>
## `GlobalMaxPool`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * GlobalMaxPool ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`GlobalMaxPool`](../ml.lm2#L6442):**

```lm2
ml\nnom\GlobalMaxPool()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_global_pool.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-56)

Source: [nnom_global_pool.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L45)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f5a472fcb20d0c81"></a>
## `GlobalSumPool`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * GlobalSumPool ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`GlobalSumPool`](../ml.lm2#L6447):**

```lm2
ml\nnom\GlobalSumPool()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_global_pool.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-89)

Source: [nnom_global_pool.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b3305d4318f040dc"></a>
## `Input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_buf` | `@` | Application buffer supplying the model's input tensor values. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Input ( nnom_3d_shape_t input_shape , void * p_buf )
```

Layer APIs ****** (a summary for each individual layer's files)

input/output

**Native result:** `nnom_layer_t *`.

**Call shape [`Input`](../ml.lm2#L4530):**

```lm2
ml\nnom\Input(input_input_shape input_p_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_input.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-73)

Source: [nnom_layers.h:70](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L70) · [nnom_input.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L50)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_777da4b86c1089c7"></a>
## `Lambda`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `run` | `Lambda_run_callback` | run method, required |
| `build` | `Lambda_build_callback` | optional, call default_build() if left null |
| `free` | `Lambda_free_callback` | not required if no resources needs to be deleted, can be left null. |
| `parameters` | `@` | Application-defined parameter block stored in the custom layer for its callbacks. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Lambda ( nnom_status_t ( * run ) ( nnom_layer_t * ) , nnom_status_t ( * build ) ( nnom_layer_t * ) , nnom_status_t ( * free ) ( nnom_layer_t * ) , void * parameters )
```

Lambda Layers

TODO: extended to multiple IO layer

**Native result:** `nnom_layer_t *`.

**Call shape [`Lambda`](../ml.lm2#L4386):**

```lm2
ml\nnom\Lambda(input_run input_build input_free input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_lambda.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=en#line-35)

Source: [nnom_lambda.c:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lambda.c#L34) · [nnom_layers.h:122](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L122) · [nnom_layers.h:123](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L123) · [nnom_layers.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L124) · [nnom_layers.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L125) · [nnom_layers.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_layers.h#L123)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f0c6fb462b668c3f"></a>
## `LeakyReLU`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alpha` | `float` | Slope of the negative-input branch of the rectifier. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * LeakyReLU ( float alpha )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`LeakyReLU`](../ml.lm2#L4285):**

```lm2
ml\nnom\LeakyReLU(input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-76)

Source: [nnom_activation.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: LeakyReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L75)


<a id="method-capi_e883d751f3e36176"></a>
## `MaxPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * MaxPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

Pooling

**Native result:** `nnom_layer_t *`.

**Call shape [`MaxPool`](../ml.lm2#L4510):**

```lm2
ml\nnom\MaxPool(input_k input_s input_pad_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_maxpool.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-50)

Source: [nnom_layers.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L77) · [nnom_maxpool.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_74ff5ca3067b0c2e"></a>
## `Mult`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oshift` | `int16_t` | Bit shift used to requantize the arithmetic layer's output. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Mult ( int16_t oshift )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Mult`](../ml.lm2#L4313):**

```lm2
ml\nnom\Mult(input_oshift)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-78)

Source: [nnom_matrix.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7b968485d5f1165c"></a>
## `Output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_buf` | `@` | Application buffer receiving the model's output tensor values. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Output ( nnom_3d_shape_t output_shape , void * p_buf )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Output`](../ml.lm2#L4541):**

```lm2
ml\nnom\Output(input_output_shape input_p_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_output.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-37)

Source: [nnom_output.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_81822521dc0bb300"></a>
## `ReLU`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * ReLU ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`ReLU`](../ml.lm2#L6452):**

```lm2
ml\nnom\ReLU()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_activation.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-65)

Source: [nnom_activation.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: ReLU](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L74)


<a id="method-capi_631bb4434c300d55"></a>
## `Sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Sigmoid ( int32_t dec_bit )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Sigmoid`](../ml.lm2#L4352):**

```lm2
ml\nnom\Sigmoid(input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-98)

Source: [nnom_activation.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: Sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L77)


<a id="method-capi_46c5bc5403c19c25"></a>
## `Softmax`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Softmax ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Softmax`](../ml.lm2#L6457):**

```lm2
ml\nnom\Softmax()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_softmax.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-35)

Source: [nnom_softmax.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_462830a70a9a29d8"></a>
## `Sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `oshift` | `int16_t` | Bit shift used to requantize the arithmetic layer's output. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Sub ( int16_t oshift )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Sub`](../ml.lm2#L4318):**

```lm2
ml\nnom\Sub(input_oshift)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-66)

Source: [nnom_matrix.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_65ea572fc88567fb"></a>
## `SumPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * SumPool ( nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_padding_t pad_type )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`SumPool`](../ml.lm2#L4517):**

```lm2
ml\nnom\SumPool(input_k input_s input_pad_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_sumpool.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-46)

Source: [nnom_sumpool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_af9166d408ecf37e"></a>
## `TanH`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * TanH ( int32_t dec_bit )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`TanH`](../ml.lm2#L4357):**

```lm2
ml\nnom\TanH(input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-109)

Source: [nnom_activation.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: TanH](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L78)


<a id="method-capi_26eaaf041b5be505"></a>
## `UpSample`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kernel` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * UpSample ( nnom_3d_shape_t kernel )
```

padding, cropping, upsample

up sampling layer

**Native result:** `nnom_layer_t *`.

**Call shape [`UpSample`](../ml.lm2#L6242):**

```lm2
ml\nnom\UpSample(input_kernel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_upsample.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-31)

Source: [nnom_upsample.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L30) · [nnom_layers.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L85) · [nnom_upsample.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_40274caf359f8e2e"></a>
## `ZeroPadding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pad` | `nnom_border_t` | Top, bottom, left, and right extents filled with zeros. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * ZeroPadding ( nnom_border_t pad )
```

Zero padding layer

**Native result:** `nnom_layer_t *`.

**Call shape [`ZeroPadding`](../ml.lm2#L6289):**

```lm2
ml\nnom\ZeroPadding(input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_zero_padding.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-31)

Source: [nnom_zero_padding.c:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_zero_padding.c#L30) · [nnom_zero_padding.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ffc3592989af783c"></a>
## `act_adv_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `negative_slope` | `float` | Slope of the negative-input branch of the rectifier. † |
| `max` | `float` | Upper clipping value for the rectifier output. † |
| `threshold` | `float` | Input threshold separating the rectifier branches. † |

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_adv_relu ( float negative_slope , float max , float threshold )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_adv_relu`](../ml.lm2#L4298):**

```lm2
ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-301)

Source: [nnom_activation.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: act_adv_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L83)


<a id="method-capi_3df1ce437298ca0d"></a>
## `act_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `act` | `@nnom_activation_t` | Activation object containing its run function, tensor reference, and activation kind. † |

```c
void act_delete ( nnom_activation_t * act )
```

activation delete

**Native result:** `void`.

**Call shape [`act_delete`](../ml.lm2#L6763):**

```lm2
ml\nnom\act_delete(input_act)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-119)

Source: [nnom_activation.h:65](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L65) · [nnom_activation.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_delete](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L66)


<a id="method-capi_3a6ee1d1e020d8f3"></a>
## `act_get_dec_bit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `nnom_activation_type_t` | Activation kind used to determine its output quantization format. † |
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `int32_t`.

```c
int32_t act_get_dec_bit ( nnom_activation_type_t type , int32_t dec_bit )
```

utils

return the decimal bit if the activation will change the q format of the layer.

**Native result:** `int32_t`.

**Call shape [`act_get_dec_bit`](../ml.lm2#L4576):**

```lm2
ml\nnom\act_get_dec_bit(input_type input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-364)

Source: [nnom_activation.c:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L363) · [nnom_activation.h:89](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L89) · [nnom_activation.h:90](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L90)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_get_dec_bit](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L90)


<a id="method-capi_5779c65283fd1d8d"></a>
## `act_hard_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_hard_sigmoid ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_hard_sigmoid`](../ml.lm2#L4328):**

```lm2
ml\nnom\act_hard_sigmoid(input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-351)

Source: [nnom_activation.h:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_hard_sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L87)


<a id="method-capi_e78f1ca0ec9f4899"></a>
## `act_hard_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_hard_tanh ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_hard_tanh`](../ml.lm2#L4333):**

```lm2
ml\nnom\act_hard_tanh(input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-339)

Source: [nnom_activation.h:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_hard_tanh](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L86)


<a id="method-capi_070df2774fa92636"></a>
## `act_leaky_relu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alpha` | `float` | Slope of the negative-input branch of the rectifier. † |

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_leaky_relu ( float alpha )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_leaky_relu`](../ml.lm2#L4276):**

```lm2
ml\nnom\act_leaky_relu(input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-289)

Source: [nnom_activation.h:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: act_leaky_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L82)


<a id="method-capi_50ec4b260ac8d5fc"></a>
## `act_relu`

### Arguments

No arguments.

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_relu ( void )
```

Activation APIs Softmax is not considered as activation in NNoM, Softmax is in layer API.

**Native result:** `nnom_activation_t *`.

**Call shape [`act_relu`](../ml.lm2#L6419):**

```lm2
ml\nnom\act_relu()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom_activation.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-278)

Source: [nnom_layers.h:180](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L180) · [nnom_activation.h:81](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: act_relu](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L81)


<a id="method-capi_a2a55bc5bae98281"></a>
## `act_sigmoid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_sigmoid ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_sigmoid`](../ml.lm2#L4338):**

```lm2
ml\nnom\act_sigmoid(input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-327)

Source: [nnom_activation.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_sigmoid](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L85)


<a id="method-capi_43e77e2491ef2a2c"></a>
## `act_tanh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_tanh ( int32_t dec_bit )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_tanh`](../ml.lm2#L4343):**

```lm2
ml\nnom\act_tanh(input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-315)

Source: [nnom_activation.h:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_tanh](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L84)


<a id="method-capi_13f3e328c1d7bf1b"></a>
## `act_tensor_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `act` | `@nnom_activation_t` | Activation object containing its run function, tensor reference, and activation kind. † |
| `tensor` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t act_tensor_run ( nnom_activation_t * act , nnom_tensor_t * tensor )
```

a direct api on tensor

a direct api to run activate a tensor

**Native result:** `nnom_status_t`.

**Call shape [`act_tensor_run`](../ml.lm2#L5625):**

```lm2
ml\nnom\act_tensor_run(input_act input_tensor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-383)

Source: [nnom_activation.c:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L382) · [nnom_activation.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L68) · [nnom_activation.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L69)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: act_tensor_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L69)


<a id="method-capi_b56458dbcd3aa42c"></a>
## `activation_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t activation_free ( nnom_layer_t * layer )
```

activation takes act instance which is created. therefore, it must be free when activation is deleted. this is the callback in layer->free

**Native result:** `nnom_status_t`.

**Call shape [`activation_free`](../ml.lm2#L6808):**

```lm2
ml\nnom\activation_free(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-125)

Source: [nnom_activation.c:123](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_activation.c#L123) · [nnom_activation.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: activation_free](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L63)


<a id="method-capi_914f42324f2871c1"></a>
## `activation_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t activation_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`activation_run`](../ml.lm2#L6814):**

```lm2
ml\nnom\activation_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_activation.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-132)

Source: [nnom_activation.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L61) · [nnom_activation.h:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: activation_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_activation.h#L62)


<a id="method-capi_cd9e5d4fa18598d3"></a>
## `add_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t add_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`add_run`](../ml.lm2#L6819):**

```lm2
ml\nnom\add_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-145)

Source: [nnom_matrix.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_198fe1634901afc1"></a>
## `add_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_matrix_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * add_s ( const nnom_matrix_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`add_s`](../ml.lm2#L6644):**

```lm2
ml\nnom\add_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-30)

Source: [nnom_matrix.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L51) · [nnom_matrix.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L52)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b315f5ec8287d934"></a>
## `avgpool_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t avgpool_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`avgpool_build`](../ml.lm2#L6824):**

```lm2
ml\nnom\avgpool_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_avgpool.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-65)

Source: [nnom_layers.h:143](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L143)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b4b6b3f2cea7c431"></a>
## `avgpool_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t avgpool_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`avgpool_run`](../ml.lm2#L6829):**

```lm2
ml\nnom\avgpool_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_avgpool.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-82)

Source: [nnom_avgpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a7f1d37a6e29cf51"></a>
## `avgpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * avgpool_s ( const nnom_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`avgpool_s`](../ml.lm2#L6665):**

```lm2
ml\nnom\avgpool_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_avgpool.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-27)

Source: [nnom_avgpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L38) · [nnom_avgpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_700b76a322c16251"></a>
## `avgpooling_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t avgpooling_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call form `avgpooling_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [nnom_avgpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L34) · [nnom_avgpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_avgpool.h#L35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_85e99524301a214e"></a>
## `baselayer_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_layer_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * baselayer_s ( const nnom_layer_config_t * config )
```

API

this layer copys the input to the output

**Native result:** `nnom_layer_t *`.

**Call shape [`baselayer_s`](../ml.lm2#L6622):**

```lm2
ml\nnom\baselayer_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_baselayer.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-24)

Source: [nnom_baselayer.c:22](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L22) · [nnom_baselayer.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L35) · [nnom_baselayer.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0a0a3d75f0798008"></a>
## `border`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `top` | `size_t` | Extent of the top border in spatial elements. † |
| `bottom` | `size_t` | Extent of the bottom border in spatial elements. † |
| `left` | `size_t` | Extent of the left border in spatial elements. † |
| `right` | `size_t` | Extent of the right border in spatial elements. † |

**LMX result type:** `nnom_border_t`.

```c
nnom_border_t border ( size_t top , size_t bottom , size_t left , size_t right )
```

**Native result:** `nnom_border_t`.

**Call shape [`border`](../ml.lm2#L7314):**

```lm2
ml\nnom\border(input_top input_bottom input_left input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-49)

Source: [nnom_layers.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b59815fbe3f89038"></a>
## `check_model_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model_version` | `ulong` | Version encoded by the generated model, checked against the runtime. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t check_model_version ( unsigned long model_version )
```

check version

**Native result:** `nnom_status_t`.

**Call shape [`check_model_version`](../ml.lm2#L7325):**

```lm2
ml\nnom\check_model_version(input_model_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1091)

Source: [nnom.h:401](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L401) · [nnom.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: check_model_version](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L402)


<a id="method-capi_53abb74e81bf1a55"></a>
## `chw2hwc_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_in` | `@q7_t` | Quantized input tensor in channel-height-width order. † |
| `p_out` | `@q7_t` | Destination tensor in height-width-channel order. † |

```c
void chw2hwc_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

(deprecated) change format from CHW to HWC the shape of the data, input data, output data

**Native result:** `void`.

**Call shape [`chw2hwc_q7`](../ml.lm2#L4555):**

```lm2
ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-228)

Source: [nnom_tensor.c:225](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L225) · [nnom_tensor.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4e8eafbeb45ef2ef"></a>
## `concat_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t concat_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`concat_build`](../ml.lm2#L6835):**

```lm2
ml\nnom\concat_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_concat.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-66)

Source: [nnom_concat.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L42) · [nnom_concat.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3577cf86ce9b28dc"></a>
## `concat_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t concat_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`concat_run`](../ml.lm2#L6840):**

```lm2
ml\nnom\concat_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_concat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-149)

Source: [nnom_concat.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ad8643fc0145c62b"></a>
## `concat_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_concat_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * concat_s ( const nnom_concat_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`concat_s`](../ml.lm2#L6506):**

```lm2
ml\nnom\concat_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_concat.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-22)

Source: [nnom_concat.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L46) · [nnom_concat.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_concat.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bc35a819feb51921"></a>
## `conv2d_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_build`](../ml.lm2#L6845):**

```lm2
ml\nnom\conv2d_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-196)

Source: [nnom_conv2d.h:68](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L68)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ca165b49f3865489"></a>
## `conv2d_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_free`](../ml.lm2#L6850):**

```lm2
ml\nnom\conv2d_free(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-237)

Source: [nnom_conv2d.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L69)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a93424a245a88ca6"></a>
## `conv2d_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_run`](../ml.lm2#L6856):**

```lm2
ml\nnom\conv2d_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-250)

Source: [nnom_conv2d.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L66) · [nnom_conv2d.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L67)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0d261bbe71c3ffac"></a>
## `conv2d_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_conv2d_config_t` | Convolution configuration containing quantization kind, weight/bias tensors, shifts, channels, kernel, stride, padding, and dilation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * conv2d_s ( const nnom_conv2d_config_t * config )
```

API

a machine friendly api, with suffix _s for structured configuration.

**Native result:** `nnom_layer_t *`.

**Call shape [`conv2d_s`](../ml.lm2#L6517):**

```lm2
ml\nnom\conv2d_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-29)

Source: [nnom_conv2d.c:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L28) · [nnom_conv2d.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L74) · [nnom_conv2d.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8bd5c8a849d86c56"></a>
## `conv2d_trans_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_trans_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_trans_build`](../ml.lm2#L6861):**

```lm2
ml\nnom\conv2d_trans_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d_trans.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-60)

Source: [nnom_conv2d_trans.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5c9a262844cf3f2e"></a>
## `conv2d_trans_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_trans_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_trans_run`](../ml.lm2#L6867):**

```lm2
ml\nnom\conv2d_trans_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d_trans.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-108)

Source: [nnom_conv2d_trans.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L36) · [nnom_conv2d_trans.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9bd9e56452ec791a"></a>
## `conv2d_trans_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_conv2d_config_t` | Convolution configuration containing quantization kind, weight/bias tensors, shifts, channels, kernel, stride, padding, and dilation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * conv2d_trans_s ( const nnom_conv2d_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`conv2d_trans_s`](../ml.lm2#L6523):**

```lm2
ml\nnom\conv2d_trans_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d_trans.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-23)

Source: [nnom_conv2d_trans.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L43) · [nnom_conv2d_trans.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_032f6e5c78f77aff"></a>
## `conv_output_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_length` | `uint32_t` | Input extent along the spatial dimension. † |
| `filter_size` | `uint32_t` | Undilated kernel extent along the spatial dimension. † |
| `padding` | `nnom_padding_t` | SAME/VALID padding policy used to calculate output extent. † |
| `stride` | `uint32_t` | Distance between neighboring kernel positions. † |
| `dilation` | `uint32_t` | Spacing between neighboring kernel taps. † |

**LMX result type:** `uint32_t`.

```c
uint32_t conv_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )
```

utils

keras's implementation.
source: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

**Native result:** `uint32_t`.

**Call shape [`conv_output_length`](../ml.lm2#L6201):**

```lm2
ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-183)

Source: [nnom_conv2d.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d.c#L181) · [nnom_conv2d.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L71) · [nnom_conv2d.h:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d.h#L72)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5effbaa04c5f3e97"></a>
## `conv_trans_output_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_length` | `uint32_t` | Input extent along the spatial dimension. † |
| `filter_size` | `uint32_t` | Undilated kernel extent along the spatial dimension. † |
| `padding` | `nnom_padding_t` | SAME/VALID padding policy used to calculate output extent. † |
| `stride` | `uint32_t` | Distance between neighboring kernel positions. † |
| `dilation` | `uint32_t` | Spacing between neighboring kernel taps. † |

**LMX result type:** `uint32_t`.

```c
uint32_t conv_trans_output_length ( uint32_t input_length , uint32_t filter_size , nnom_padding_t padding , uint32_t stride , uint32_t dilation )
```

utils

utils, keras method
https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

**Native result:** `uint32_t`.

**Call shape [`conv_trans_output_length`](../ml.lm2#L6211):**

```lm2
ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_conv2d_trans.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-52)

Source: [nnom_conv2d_trans.c:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_conv2d_trans.c#L49) · [nnom_conv2d_trans.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L40) · [nnom_conv2d_trans.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_conv2d_trans.h#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_15131f2ec5ae3064"></a>
## `cropping_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t cropping_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`cropping_build`](../ml.lm2#L6873):**

```lm2
ml\nnom\cropping_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_cropping.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-45)

Source: [nnom_cropping.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L36) · [nnom_cropping.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b65e910468dec551"></a>
## `cropping_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t cropping_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`cropping_run`](../ml.lm2#L6878):**

```lm2
ml\nnom\cropping_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_cropping.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-69)

Source: [nnom_cropping.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab820ce61400cb08"></a>
## `cropping_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_cropping_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * cropping_s ( const nnom_cropping_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`cropping_s`](../ml.lm2#L6540):**

```lm2
ml\nnom\cropping_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_cropping.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-22)

Source: [nnom_cropping.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L40) · [nnom_cropping.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_cropping.h#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ec892534d84d7f2d"></a>
## `default_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t default_build ( nnom_layer_t * layer )
```

method

this is call while output shape is not defined.
this will set the output shape same as input shape, and it set only the primary IO
this cannot be used as first layer, of course...

**Native result:** `nnom_status_t`.

**Call shape [`default_build`](../ml.lm2#L6884):**

```lm2
ml\nnom\default_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_baselayer.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-64)

Source: [nnom_baselayer.c:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L61) · [nnom_baselayer.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L31) · [nnom_baselayer.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ed2c8d1a532ba749"></a>
## `default_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t default_run ( nnom_layer_t * layer )
```

simply copy input to output

**Native result:** `nnom_status_t`.

**Call shape [`default_run`](../ml.lm2#L6890):**

```lm2
ml\nnom\default_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_baselayer.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-83)

Source: [nnom_baselayer.c:82](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_baselayer.c#L82) · [nnom_baselayer.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_baselayer.h#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f90f53dae7d87561"></a>
## `delete_tensor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

```c
void delete_tensor ( nnom_tensor_t * t )
```

**Native result:** `void`.

**Call shape [`delete_tensor`](../ml.lm2#L7246):**

```lm2
ml\nnom\delete_tensor(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-85)

Source: [nnom_tensor.h:24](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L24)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_261d3653ea76cab2"></a>
## `dense_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dense_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`dense_build`](../ml.lm2#L6895):**

```lm2
ml\nnom\dense_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dense.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-138)

Source: [nnom_dense.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L52)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_20b4e6c59593f34b"></a>
## `dense_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dense_free ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`dense_free`](../ml.lm2#L6901):**

```lm2
ml\nnom\dense_free(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dense.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-177)

Source: [nnom_dense.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L50) · [nnom_dense.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L51)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d88ace2fc91d6e4e"></a>
## `dense_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dense_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`dense_run`](../ml.lm2#L6906):**

```lm2
ml\nnom\dense_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dense.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-190)

Source: [nnom_dense.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_17718a848611767f"></a>
## `dense_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_dense_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * dense_s ( const nnom_dense_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`dense_s`](../ml.lm2#L6551):**

```lm2
ml\nnom\dense_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dense.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-27)

Source: [nnom_dense.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L55) · [nnom_dense.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dense.h#L56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2a1530d01bb3eea1"></a>
## `dilation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `size_t` | Vertical component of the kernel dilation. † |
| `w` | `size_t` | Horizontal component of the kernel dilation. † |

**LMX result type:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t dilation ( size_t h , size_t w )
```

**Native result:** `nnom_3d_shape_t`.

**Call shape [`dilation`](../ml.lm2#L7258):**

```lm2
ml\nnom\dilation(input_h input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-44)

Source: [nnom_layers.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L31)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6b140c4bff2eac4a"></a>
## `dw_conv2d_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dw_conv2d_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`dw_conv2d_build`](../ml.lm2#L6912):**

```lm2
ml\nnom\dw_conv2d_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dw_conv2d.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-53)

Source: [nnom_dw_conv2d.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L31) · [nnom_dw_conv2d.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_627b5df4b8d7471a"></a>
## `dw_conv2d_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dw_conv2d_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`dw_conv2d_run`](../ml.lm2#L6917):**

```lm2
ml\nnom\dw_conv2d_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dw_conv2d.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-95)

Source: [nnom_dw_conv2d.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_107c8e98a8918a2e"></a>
## `dw_conv2d_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_conv2d_config_t` | Convolution configuration containing quantization kind, weight/bias tensors, shifts, channels, kernel, stride, padding, and dilation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * dw_conv2d_s ( const nnom_conv2d_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`dw_conv2d_s`](../ml.lm2#L6529):**

```lm2
ml\nnom\dw_conv2d_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_dw_conv2d.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-27)

Source: [nnom_dw_conv2d.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L35) · [nnom_dw_conv2d.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_dw_conv2d.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ec8152a0fb950fe3"></a>
## `flatten_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t flatten_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`flatten_build`](../ml.lm2#L6923):**

```lm2
ml\nnom\flatten_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_flatten.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-63)

Source: [nnom_flatten.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L34) · [nnom_flatten.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_18270a31582363bd"></a>
## `flatten_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t flatten_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`flatten_run`](../ml.lm2#L6928):**

```lm2
ml\nnom\flatten_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_flatten.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-77)

Source: [nnom_flatten.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8fd626948dd258df"></a>
## `flatten_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_flatten_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * flatten_s ( const nnom_flatten_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`flatten_s`](../ml.lm2#L6562):**

```lm2
ml\nnom\flatten_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_flatten.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-22)

Source: [nnom_flatten.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L38) · [nnom_flatten.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_flatten.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5913414ae700843a"></a>
## `global_avgpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_global_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * global_avgpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`global_avgpool_s`](../ml.lm2#L6572):**

```lm2
ml\nnom\global_avgpool_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_global_pool.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-33)

Source: [nnom_global_pool.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L42)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d037d947e3ca8563"></a>
## `global_maxpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_global_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * global_maxpool_s ( const nnom_global_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`global_maxpool_s`](../ml.lm2#L6578):**

```lm2
ml\nnom\global_maxpool_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_global_pool.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-23)

Source: [nnom_global_pool.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L40) · [nnom_global_pool.h:41](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L41)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_905a1895b075a791"></a>
## `global_pool_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t global_pool_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`global_pool_build`](../ml.lm2#L6934):**

```lm2
ml\nnom\global_pool_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_global_pool.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-106)

Source: [nnom_global_pool.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L37) · [nnom_global_pool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L38)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_916786ad1381f1d6"></a>
## `global_sumpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_global_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * global_sumpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`global_sumpool_s`](../ml.lm2#L6583):**

```lm2
ml\nnom\global_sumpool_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_global_pool.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-44)

Source: [nnom_global_pool.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_global_pool.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_cead04f548dd7a16"></a>
## `gru_cell_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t gru_cell_build ( nnom_rnn_cell_t * cell )
```

the state buffer and computational buffer shape of the cell

**Native result:** `nnom_status_t`.

**Call shape [`gru_cell_build`](../ml.lm2#L7141):**

```lm2
ml\nnom\gru_cell_build(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_gru_cell.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-59)

Source: [nnom_gru_cell.c:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_gru_cell.c#L58) · [nnom_gru_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4d6be1710260f93d"></a>
## `gru_cell_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t gru_cell_free ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`gru_cell_free`](../ml.lm2#L7146):**

```lm2
ml\nnom\gru_cell_free(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_gru_cell.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-53)

Source: [nnom_gru_cell.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L52)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_f6c4ee06d263f9bf"></a>
## `gru_cell_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t gru_cell_run ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`gru_cell_run`](../ml.lm2#L7151):**

```lm2
ml\nnom\gru_cell_run(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [nnom_gru_cell.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-119) · [nnom_gru_cell.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-231)

Source: [nnom_gru_cell.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2b8e9b65e34516af"></a>
## `gru_cell_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_gru_cell_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * gru_cell_s ( const nnom_gru_cell_config_t * config )
```

gru

**Native result:** `nnom_rnn_cell_t *`.

**Call shape [`gru_cell_s`](../ml.lm2#L6594):**

```lm2
ml\nnom\gru_cell_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_gru_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-27)

Source: [nnom_gru_cell.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L49) · [nnom_gru_cell.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_gru_cell.h#L50)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2509e8fcef52db6d"></a>
## `hwc2chw_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_in` | `@q7_t` | Quantized input tensor in height-width-channel order. † |
| `p_out` | `@q7_t` | Destination tensor in channel-height-width order. † |

```c
void hwc2chw_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

deprecated.

(deprecated by tensor_hwc2chw version)
change format from CHW to HWC
the shape of the data, input data, output data

**Native result:** `void`.

**Call shape [`hwc2chw_q7`](../ml.lm2#L4563):**

```lm2
ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-210)

Source: [nnom_tensor.c:207](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L207) · [nnom_tensor.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L46) · [nnom_tensor.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_eada87de9c55a63c"></a>
## `input_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t input_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`input_build`](../ml.lm2#L6940):**

```lm2
ml\nnom\input_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_input.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-111)

Source: [nnom_input.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L44) · [nnom_input.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L45)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_365637df43c4e0d0"></a>
## `input_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t input_run ( nnom_layer_t * layer )
```

run

**Native result:** `nnom_status_t`.

**Call shape [`input_run`](../ml.lm2#L6946):**

```lm2
ml\nnom\input_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_input.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-126)

Source: [nnom_layers.h:151](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L151) · [nnom_input.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L46)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_797ff6c24f1b6fac"></a>
## `input_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_io_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * input_s ( const nnom_io_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`input_s`](../ml.lm2#L6605):**

```lm2
ml\nnom\input_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_input.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-22)

Source: [nnom_input.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L48) · [nnom_input.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_input.h#L49)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bb2833491776c71f"></a>
## `io_add_aux`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `targeted_io` | `@nnom_layer_io_t` | Input/output connection chain used to append or count auxiliary connections. † |

**LMX result type:** `@nnom_layer_io_t`.

```c
nnom_layer_io_t * io_add_aux ( nnom_layer_io_t * targeted_io )
```

this function is to add a new IO to current inited IO input, the targeted IO that the new IO will be added to output , the new IO

**Native result:** `nnom_layer_io_t *`.

**Call shape [`io_add_aux`](../ml.lm2#L6796):**

```lm2
ml\nnom\io_add_aux(input_targeted_io)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-70)

Source: [nnom_layers.c:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L67) · [nnom_layers.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L36) · [nnom_layers.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5b1bb39781799f1d"></a>
## `io_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `owner_layer` | `@` | Layer recorded as the owner of the initialized input/output connection. † |
| `io` | `@nnom_layer_io_t` | Input/output connection record to initialize, including tensor, owner, hook, and auxiliary links. † |

**LMX result type:** `@nnom_layer_io_t`.

```c
nnom_layer_io_t * io_init ( void * owner_layer , nnom_layer_io_t * io )
```

this function has to be used while assign a io for a layer. because the io needs to know who is its owner.

**Native result:** `nnom_layer_io_t *`.

**Call shape [`io_init`](../ml.lm2#L4604):**

```lm2
ml\nnom\io_init(input_owner_layer input_io)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-61)

Source: [nnom_layers.c:59](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_layers.c#L59) · [nnom_layers.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_1556cf05071b30c1"></a>
## `kernel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `size_t` | Vertical component of the kernel. † |
| `w` | `size_t` | Horizontal component of the kernel. † |

**LMX result type:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t kernel ( size_t h , size_t w )
```

**Native result:** `nnom_3d_shape_t`.

**Call shape [`kernel`](../ml.lm2#L7264):**

```lm2
ml\nnom\kernel(input_h input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-36)

Source: [nnom_layers.h:29](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L29)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_e6e93ebbba0b6e9a"></a>
## `local_1_minor_z_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@q15_t` | Input fixed-point values x for the elementwise result 1 − x. † |
| `des` | `@q15_t` | Destination for the fixed-point values 1 − x. † |
| `dec_bit` | `uint16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_1_minor_z_q15 ( q15_t * src , q15_t * des , uint16_t dec_bit , uint32_t size )
```

y = 1 - x

**Native result:** `void`.

**Call shape [`local_1_minor_z_q15`](../ml.lm2#L5883):**

```lm2
ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1582)

Source: [nnom_local_q15.c:1581](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1581) · [nnom_local.h:886](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L886) · [nnom_local.h:887](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L887)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_1_minor_z_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L887)


<a id="method-capi_35ce1457cd6db1f8"></a>
## `local_add_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q15_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q15_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q15_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_add_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

add

**Native result:** `void`.

**Call shape [`local_add_q15`](../ml.lm2#L5847):**

```lm2
ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1496)

Source: [nnom_local.h:873](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L873) · [nnom_local.h:874](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_add_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L874)


<a id="method-capi_25f0f68781d0f970"></a>
## `local_add_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q7_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q7_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q7_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_add_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

add

**Native result:** `void`.

**Call shape [`local_add_q7`](../ml.lm2#L6022):**

```lm2
ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1552)

Source: [nnom_local.h:424](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L424) · [nnom_local.h:425](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_add_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L425)


<a id="method-capi_5662552879bc013e"></a>
## `local_adv_relu_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `negative_slope` | `q7_t` | Negative-branch slope encoded with seven fractional bits. † |
| `max` | `q15_t` | Upper clipping value in the same fixed-point format as data. † |
| `threshold` | `q15_t` | Branch threshold in the same fixed-point format as data. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_adv_relu_q15 ( q15_t * data , q7_t negative_slope , q15_t max , q15_t threshold , uint32_t size )
```

alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

**Native result:** `void`.

**Call shape [`local_adv_relu_q15`](../ml.lm2#L5815):**

```lm2
ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1424)

Source: [nnom_local_q15.c:1422](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1422) · [nnom_local.h:894](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_adv_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L894)


<a id="method-capi_d6b156f6fa4bf2d5"></a>
## `local_adv_relu_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `alpha` | `q7_t` | Negative-branch slope encoded with seven fractional bits. † |
| `max` | `q7_t` | Upper clipping value in the same fixed-point format as data. † |
| `threshold` | `q7_t` | Branch threshold in the same fixed-point format as data. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_adv_relu_q7 ( q7_t * data , q7_t alpha , q7_t max , q7_t threshold , uint32_t size )
```

alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

**Native result:** `void`.

**Call shape [`local_adv_relu_q7`](../ml.lm2#L5990):**

```lm2
ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1520)

Source: [nnom_local.c:1518](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1518) · [nnom_local.h:405](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L405) · [nnom_local.h:407](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L407)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_adv_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L407)


<a id="method-capi_1bed58d69db1baf4"></a>
## `local_avepool_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `output_shift` | `const_uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q15_CHW`](../ml.lm2#L4653):**

```lm2
ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-65)

Source: [nnom_local.h:543](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543) · [nnom_local.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L543) · [nnom_local.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L556) · [nnom_local.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L546) · [nnom_local.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L544) · [nnom_local.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L545) · [nnom_local.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L553) · [nnom_local.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L554) · [nnom_local.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L547) · [nnom_local.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L548) · [nnom_local.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L555) · [nnom_local.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L549) · [nnom_local.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L550) · [nnom_local.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L551) · [nnom_local.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L552)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L543)


<a id="method-capi_5752fc759755568a"></a>
## `local_avepool_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `output_shift` | `const_uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q15_HWC`](../ml.lm2#L4672):**

```lm2
ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-21)

Source: [nnom_local.h:527](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527) · [nnom_local.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L527) · [nnom_local.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L540) · [nnom_local.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L530) · [nnom_local.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L528) · [nnom_local.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L529) · [nnom_local.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L537) · [nnom_local.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L538) · [nnom_local.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L531) · [nnom_local.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L532) · [nnom_local.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L539) · [nnom_local.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L533) · [nnom_local.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L534) · [nnom_local.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L535) · [nnom_local.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L536)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L527)


<a id="method-capi_f1fee081f3f8de6d"></a>
## `local_avepool_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `output_shift` | `const_uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q7_CHW`](../ml.lm2#L5149):**

```lm2
ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-67)

Source: [nnom_local.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83) · [nnom_local.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L83) · [nnom_local.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L96) · [nnom_local.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L86) · [nnom_local.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L84) · [nnom_local.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L85) · [nnom_local.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L93) · [nnom_local.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L94) · [nnom_local.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L87) · [nnom_local.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L88) · [nnom_local.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L95) · [nnom_local.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L89) · [nnom_local.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L90) · [nnom_local.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L91) · [nnom_local.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L92)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L83)


<a id="method-capi_fa7b98d5cce8863b"></a>
## `local_avepool_q7_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `output_shift` | `const_uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

Those functions/tables below are partially modifed from CMSIS-NN lib https://github.com/ARM-software/CMSIS_5

**Native result:** `void`.

**Call shape [`local_avepool_q7_HWC`](../ml.lm2#L5169):**

```lm2
ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-23)

Source: [nnom_local.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L64) · [nnom_local.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67) · [nnom_local.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L67) · [nnom_local.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L80) · [nnom_local.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L70) · [nnom_local.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L68) · [nnom_local.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L69) · [nnom_local.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L77) · [nnom_local.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L78) · [nnom_local.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L71) · [nnom_local.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L72) · [nnom_local.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L79) · [nnom_local.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L73) · [nnom_local.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L74) · [nnom_local.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L75) · [nnom_local.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L76)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_avepool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L67)


<a id="method-capi_d856c336749a3fe6"></a>
## `local_conv_trans_HWC_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const_int8_t_ptr` | Quantized input feature-map data for the transposed convolution. † |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const_uint16_t` | Left-shift bit count applied to bias before accumulation. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_conv_trans_HWC_q15_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_conv_trans_HWC_q15_nonsquare`](../ml.lm2#L4488):**

```lm2
ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-604)

Source: [nnom_local.h:692](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692) · [nnom_local.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L707) · [nnom_local.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L710) · [nnom_local.h:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L711) · [nnom_local.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L695) · [nnom_local.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L697) · [nnom_local.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L704) · [nnom_local.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L705) · [nnom_local.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L693) · [nnom_local.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L694) · [nnom_local.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L708) · [nnom_local.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L709) · [nnom_local.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L698) · [nnom_local.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L699) · [nnom_local.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L700) · [nnom_local.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L701) · [nnom_local.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L702) · [nnom_local.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L703) · [nnom_local.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L696)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_conv_trans_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L692)


<a id="method-capi_a270b6ea6a5b79aa"></a>
## `local_conv_trans_HWC_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const_int8_t_ptr` | Quantized input feature-map data for the transposed convolution. † |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const_uint16_t` | Left-shift bit count applied to bias before accumulation. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_conv_trans_HWC_q7_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_conv_trans_HWC_q7_nonsquare`](../ml.lm2#L4437):**

```lm2
ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-605)

Source: [nnom_local.h:233](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233) · [nnom_local.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L248) · [nnom_local.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L251) · [nnom_local.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L252) · [nnom_local.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L236) · [nnom_local.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L238) · [nnom_local.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L245) · [nnom_local.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L246) · [nnom_local.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L234) · [nnom_local.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L235) · [nnom_local.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L249) · [nnom_local.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L250) · [nnom_local.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L239) · [nnom_local.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L240) · [nnom_local.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L241) · [nnom_local.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L242) · [nnom_local.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L243) · [nnom_local.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L244) · [nnom_local.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L237)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_conv_trans_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L233)


<a id="method-capi_cfda8a7e6afdaeb4"></a>
## `local_convolve_CHW_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_CHW_q15_nonsquare`](../ml.lm2#L4931):**

```lm2
ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-497)

Source: [nnom_local.h:667](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667) · [nnom_local.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L667) · [nnom_local.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L685) · [nnom_local.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L682) · [nnom_local.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L688) · [nnom_local.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L689) · [nnom_local.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L670) · [nnom_local.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L672) · [nnom_local.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L679) · [nnom_local.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L680) · [nnom_local.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L668) · [nnom_local.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L669) · [nnom_local.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L686) · [nnom_local.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L687) · [nnom_local.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L673) · [nnom_local.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L674) · [nnom_local.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L683) · [nnom_local.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L675) · [nnom_local.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L676) · [nnom_local.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L684) · [nnom_local.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L677) · [nnom_local.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L678) · [nnom_local.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L671)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_CHW_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L667)


<a id="method-capi_efe2b540a0a51020"></a>
## `local_convolve_CHW_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_CHW_q7_nonsquare`](../ml.lm2#L5428):**

```lm2
ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-497)

Source: [nnom_local.h:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208) · [nnom_local.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L208) · [nnom_local.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L226) · [nnom_local.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L223) · [nnom_local.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L229) · [nnom_local.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L230) · [nnom_local.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L211) · [nnom_local.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L213) · [nnom_local.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L220) · [nnom_local.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L221) · [nnom_local.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L209) · [nnom_local.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L210) · [nnom_local.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L227) · [nnom_local.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L228) · [nnom_local.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L214) · [nnom_local.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L215) · [nnom_local.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L224) · [nnom_local.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L216) · [nnom_local.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L217) · [nnom_local.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L225) · [nnom_local.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L218) · [nnom_local.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L219) · [nnom_local.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L212)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_CHW_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L208)


<a id="method-capi_aae3cce675cf2043"></a>
## `local_convolve_HWC_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_HWC_q15_nonsquare`](../ml.lm2#L4958):**

```lm2
ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-420)

Source: [nnom_local.h:643](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643) · [nnom_local.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L643) · [nnom_local.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L661) · [nnom_local.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L658) · [nnom_local.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L664) · [nnom_local.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L665) · [nnom_local.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L646) · [nnom_local.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L648) · [nnom_local.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L655) · [nnom_local.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L656) · [nnom_local.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L644) · [nnom_local.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L645) · [nnom_local.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L662) · [nnom_local.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L663) · [nnom_local.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L649) · [nnom_local.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L650) · [nnom_local.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L659) · [nnom_local.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L651) · [nnom_local.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L652) · [nnom_local.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L660) · [nnom_local.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L653) · [nnom_local.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L654) · [nnom_local.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L647)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L643)


<a id="method-capi_7a70ab1e9c57dd75"></a>
## `local_convolve_HWC_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_HWC_q7_nonsquare`](../ml.lm2#L5455):**

```lm2
ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-421)

Source: [nnom_local.h:183](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183) · [nnom_local.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L183) · [nnom_local.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L201) · [nnom_local.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L198) · [nnom_local.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L204) · [nnom_local.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L205) · [nnom_local.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L186) · [nnom_local.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L188) · [nnom_local.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L195) · [nnom_local.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L196) · [nnom_local.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L184) · [nnom_local.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L185) · [nnom_local.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L202) · [nnom_local.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L203) · [nnom_local.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L189) · [nnom_local.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L190) · [nnom_local.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L199) · [nnom_local.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L191) · [nnom_local.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L192) · [nnom_local.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L200) · [nnom_local.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L193) · [nnom_local.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L194) · [nnom_local.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L187)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_convolve_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L183)


<a id="method-capi_5567691e640b7c7b"></a>
## `local_cropping_CHW_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_CHW_q15`](../ml.lm2#L4833):**

```lm2
ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-985)

Source: [nnom_local.h:800](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800) · [nnom_local.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L800) · [nnom_local.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L808) · [nnom_local.h:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L803) · [nnom_local.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L801) · [nnom_local.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L802) · [nnom_local.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L809) · [nnom_local.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L805) · [nnom_local.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L806) · [nnom_local.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L807) · [nnom_local.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L804)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_CHW_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L800)


<a id="method-capi_662a5b23e56c19ef"></a>
## `local_cropping_CHW_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_CHW_q7`](../ml.lm2#L5330):**

```lm2
ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-985)

Source: [nnom_local.h:341](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341) · [nnom_local.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L341) · [nnom_local.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L349) · [nnom_local.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L344) · [nnom_local.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L342) · [nnom_local.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L343) · [nnom_local.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L350) · [nnom_local.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L346) · [nnom_local.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L347) · [nnom_local.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L348) · [nnom_local.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L345)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_CHW_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L341)


<a id="method-capi_766c3d1b6c398061"></a>
## `local_cropping_HWC_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_HWC_q15`](../ml.lm2#L4848):**

```lm2
ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-952)

Source: [nnom_local.h:788](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788) · [nnom_local.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L788) · [nnom_local.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L796) · [nnom_local.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L791) · [nnom_local.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L789) · [nnom_local.h:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L790) · [nnom_local.h:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L797) · [nnom_local.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L793) · [nnom_local.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L794) · [nnom_local.h:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L795) · [nnom_local.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L792)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_HWC_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L788)


<a id="method-capi_a69114c43f0fb0a3"></a>
## `local_cropping_HWC_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_HWC_q7`](../ml.lm2#L5345):**

```lm2
ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-952)

Source: [nnom_local.h:329](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329) · [nnom_local.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L329) · [nnom_local.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L337) · [nnom_local.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L332) · [nnom_local.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L330) · [nnom_local.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L331) · [nnom_local.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L338) · [nnom_local.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L334) · [nnom_local.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L335) · [nnom_local.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L336) · [nnom_local.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L333)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_cropping_HWC_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L329)


<a id="method-capi_d2897f108f255f7e"></a>
## `local_depthwise_separable_conv_CHW_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../ml.lm2#L4985):**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-796)

Source: [nnom_local.h:739](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739) · [nnom_local.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L739) · [nnom_local.h:757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L757) · [nnom_local.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L754) · [nnom_local.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L760) · [nnom_local.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L761) · [nnom_local.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L742) · [nnom_local.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L744) · [nnom_local.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L751) · [nnom_local.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L752) · [nnom_local.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L740) · [nnom_local.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L741) · [nnom_local.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L758) · [nnom_local.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L759) · [nnom_local.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L745) · [nnom_local.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L746) · [nnom_local.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L755) · [nnom_local.h:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L747) · [nnom_local.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L748) · [nnom_local.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L756) · [nnom_local.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L749) · [nnom_local.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L750) · [nnom_local.h:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L743)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_CHW_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L739)


<a id="method-capi_7fc4c3d2e3704bf6"></a>
## `local_depthwise_separable_conv_CHW_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../ml.lm2#L5482):**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-794)

Source: [nnom_local.h:280](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280) · [nnom_local.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L280) · [nnom_local.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L298) · [nnom_local.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L295) · [nnom_local.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L301) · [nnom_local.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L302) · [nnom_local.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L283) · [nnom_local.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L285) · [nnom_local.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L292) · [nnom_local.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L293) · [nnom_local.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L281) · [nnom_local.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L282) · [nnom_local.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L299) · [nnom_local.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L300) · [nnom_local.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L286) · [nnom_local.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L287) · [nnom_local.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L296) · [nnom_local.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L288) · [nnom_local.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L289) · [nnom_local.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L297) · [nnom_local.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L290) · [nnom_local.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L291) · [nnom_local.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L284)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_CHW_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L280)


<a id="method-capi_21748bc3c4387762"></a>
## `local_depthwise_separable_conv_HWC_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../ml.lm2#L5012):**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-724)

Source: [nnom_local.h:714](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714) · [nnom_local.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L714) · [nnom_local.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L732) · [nnom_local.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L729) · [nnom_local.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L735) · [nnom_local.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L736) · [nnom_local.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L717) · [nnom_local.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L719) · [nnom_local.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L726) · [nnom_local.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L727) · [nnom_local.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L715) · [nnom_local.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L716) · [nnom_local.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L733) · [nnom_local.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L734) · [nnom_local.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L720) · [nnom_local.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L721) · [nnom_local.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L730) · [nnom_local.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L722) · [nnom_local.h:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L723) · [nnom_local.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L731) · [nnom_local.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L724) · [nnom_local.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L725) · [nnom_local.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L718)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_HWC_q15_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L714)


<a id="method-capi_f7c0467fd2f7dc53"></a>
## `local_depthwise_separable_conv_HWC_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `wt` | `@const_q7_t` | kernel weights |
| `ch_im_out` | `const_uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const_uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const_uint16_t` | filter kernel size y |
| `padding_x` | `const_uint16_t` | padding sizes x |
| `padding_y` | `const_uint16_t` | padding sizes y |
| `stride_x` | `const_uint16_t` | stride x |
| `stride_y` | `const_uint16_t` | stride y |
| `dilation_x` | `const_uint16_t` | dilation x |
| `dilation_y` | `const_uint16_t` | dilation y |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `@const_nnom_qformat_param_t` | bias shifts |
| `out_shift` | `@const_nnom_qformat_param_t` | output shift |
| `q_type` | `const_nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../ml.lm2#L5509):**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-722)

Source: [nnom_local.h:255](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255) · [nnom_local.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L255) · [nnom_local.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L273) · [nnom_local.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L270) · [nnom_local.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L276) · [nnom_local.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L277) · [nnom_local.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L258) · [nnom_local.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L260) · [nnom_local.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L267) · [nnom_local.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L268) · [nnom_local.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L256) · [nnom_local.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L257) · [nnom_local.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L274) · [nnom_local.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L275) · [nnom_local.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L261) · [nnom_local.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L262) · [nnom_local.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L271) · [nnom_local.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L263) · [nnom_local.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L264) · [nnom_local.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L272) · [nnom_local.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L265) · [nnom_local.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L266) · [nnom_local.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L259)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_depthwise_separable_conv_HWC_q7_nonsquare](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L255)


<a id="method-capi_133c764da66c1ea2"></a>
## `local_dot_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q15_t` | pointer to vector |
| `pM` | `@const_q15_t` | pointer to matrix |
| `dim_vec` | `const_uint16_t` | length of the vector |
| `num_of_rows` | `const_uint16_t` | numCol of A |
| `out_shift` | `const_uint16_t` | amount of right-shift for output |
| `pOut` | `@q15_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q15 ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q15`](../ml.lm2#L5047):**

```lm2
ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1016)

Source: [nnom_local.h:813](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813) · [nnom_local.h:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L815) · [nnom_local.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L816) · [nnom_local.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L817) · [nnom_local.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L814) · [nnom_local.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L813)


<a id="method-capi_d189fe571d39b18f"></a>
## `local_dot_q15_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q15_t` | Input feature vector multiplied by the weight matrix. † |
| `pM` | `@const_q15_t` | Weight-matrix coefficients producing one result per output row. † |
| `dim_vec` | `const_uint16_t` | Length of the input vector and each matrix row. † |
| `num_of_rows` | `const_uint16_t` | Number of weight-matrix rows and output vector elements. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `pOut` | `@q15_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q15_opt ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q15_opt`](../ml.lm2#L5057):**

```lm2
ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1034)

Source: [nnom_local.h:820](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q15_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L820)


<a id="method-capi_e465bd1f2dd310f1"></a>
## `local_dot_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q7_t` | pointer to vector |
| `pM` | `@const_q7_t` | pointer to matrix |
| `dim_vec` | `const_uint16_t` | length of the vector |
| `num_of_rows` | `const_uint16_t` | numCol of A |
| `out_shift` | `const_uint16_t` | amount of right-shift for output |
| `pOut` | `@q7_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q7`](../ml.lm2#L5541):**

```lm2
ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1120)

Source: [nnom_local.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381) · [nnom_local.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L383) · [nnom_local.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L384) · [nnom_local.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L385) · [nnom_local.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L382) · [nnom_local.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L381)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L381)


<a id="method-capi_0066e4d819140266"></a>
## `local_dot_q7_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q7_t` | pointer to vector |
| `pM` | `@const_q7_t` | pointer to matrix |
| `dim_vec` | `const_uint16_t` | length of the vector |
| `num_of_rows` | `const_uint16_t` | numCol of A |
| `out_shift` | `const_uint16_t` | amount of right-shift for output |
| `pOut` | `@q7_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

matrix dot, it takes reorderd weight as input, (see dense layer for detail. this is basiclly a dense opt without bias)

**Native result:** `void`.

**Call shape [`local_dot_q7_opt`](../ml.lm2#L5553):**

```lm2
ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1016)

Source: [nnom_local.h:372](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L372) · [nnom_local.h:374](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374) · [nnom_local.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L376) · [nnom_local.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L377) · [nnom_local.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L378) · [nnom_local.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L375) · [nnom_local.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L374)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_dot_q7_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L374)


<a id="method-capi_8afbdfa0d3fbb5bd"></a>
## `local_fully_connected_mat_q7_vec_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q15_t` | pointer to vector |
| `pM` | `@const_q7_t` | pointer to matrix |
| `dim_vec` | `const_uint16_t` | length of the vector |
| `num_of_rows` | `const_uint16_t` | numCol of A |
| `bias_shift` | `const_uint16_t` | amount of left-shift for bias |
| `out_shift` | `const_uint16_t` | amount of right-shift for output |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q15_t` | output |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_mat_q7_vec_q15 ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

original implementation this support none bias, the it will perform like a dot. set the `bias=NULL` to work

**Native result:** `void`.

**Call shape [`local_fully_connected_mat_q7_vec_q15`](../ml.lm2#L5083):**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236)

Source: [nnom_local.h:827](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L827) · [nnom_local.h:830](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830) · [nnom_local.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L834) · [nnom_local.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L832) · [nnom_local.h:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L833) · [nnom_local.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L835) · [nnom_local.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L831) · [nnom_local.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L837) · [nnom_local.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L830) · [nnom_local.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1264) · [nnom_local.c:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1138) · [nnom_local_q15.c:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1236) · [nnom_local_q15.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_mat_q7_vec_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L830)


<a id="method-capi_68d40c0480e847a0"></a>
## `local_fully_connected_mat_q7_vec_q15_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q15_t` | Input feature vector multiplied by the weight matrix. † |
| `pM` | `@const_q7_t` | Weight-matrix coefficients producing one result per output row. † |
| `dim_vec` | `const_uint16_t` | Length of the input vector and each matrix row. † |
| `num_of_rows` | `const_uint16_t` | Number of weight-matrix rows and output vector elements. † |
| `bias_shift` | `const_uint16_t` | Left-shift bit count applied to bias before accumulation. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q15_t` | Output vector receiving quantized matrix-vector products. † |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_mat_q7_vec_q15_opt ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_mat_q7_vec_q15_opt`](../ml.lm2#L5096):**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

Source: [nnom_local.h:842](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842) · [nnom_local.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1264) · [nnom_local.c:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1138) · [nnom_local_q15.c:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1236) · [nnom_local_q15.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_mat_q7_vec_q15_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L842)


<a id="method-capi_2a6f974d7f1c7032"></a>
## `local_fully_connected_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q7_t` | pointer to vector |
| `pM` | `@const_q7_t` | pointer to matrix |
| `dim_vec` | `const_uint16_t` | length of the vector |
| `num_of_rows` | `const_uint16_t` | numCol of A |
| `bias_shift` | `const_uint16_t` | amount of left-shift for bias |
| `out_shift` | `const_uint16_t` | amount of right-shift for output |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q7_t` | output operand |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_q7`](../ml.lm2#L5578):**

```lm2
ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264)

Source: [nnom_local.h:363](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363) · [nnom_local.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L367) · [nnom_local.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L365) · [nnom_local.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L366) · [nnom_local.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L368) · [nnom_local.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L364) · [nnom_local.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L369) · [nnom_local.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L363) · [nnom_local.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1264) · [nnom_local.c:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1138) · [nnom_local_q15.c:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1236) · [nnom_local_q15.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L363)


<a id="method-capi_befe592940661307"></a>
## `local_fully_connected_q7_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `@const_q7_t` | pointer to vector |
| `pM` | `@const_q7_t` | pointer to matrix |
| `dim_vec` | `const_uint16_t` | length of the vector |
| `num_of_rows` | `const_uint16_t` | numCol of A |
| `bias_shift` | `const_uint16_t` | amount of left-shift for bias |
| `out_shift` | `const_uint16_t` | amount of right-shift for output |
| `bias` | `@const_q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q7_t` | output operand |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_q7_opt`](../ml.lm2#L5591):**

```lm2
ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138)

Source: [nnom_local.h:353](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353) · [nnom_local.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L357) · [nnom_local.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L355) · [nnom_local.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L356) · [nnom_local.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L358) · [nnom_local.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L354) · [nnom_local.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L359) · [nnom_local.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L353) · [nnom_local.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1264) · [nnom_local.c:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L1138) · [nnom_local_q15.c:1236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1236) · [nnom_local_q15.c:1118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local_q15.c#L1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_fully_connected_q7_opt](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L353)


<a id="method-capi_f4e2f9cb4d15b702"></a>
## `local_hard_sigmoid_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_sigmoid_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

**Native result:** `void`.

**Call shape [`local_hard_sigmoid_q15`](../ml.lm2#L5908):**

```lm2
ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1337)

Source: [nnom_local_q15.c:1333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1333) · [nnom_local.h:890](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_sigmoid_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L890)


<a id="method-capi_dcf8fd45aefc8217"></a>
## `local_hard_sigmoid_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

**Native result:** `void`.

**Call shape [`local_hard_sigmoid_q7`](../ml.lm2#L6068):**

```lm2
ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1363)

Source: [nnom_local.c:1359](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1359) · [nnom_local.h:409](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L409) · [nnom_local.h:413](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L413)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_sigmoid_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L413)


<a id="method-capi_78619ad717deac22"></a>
## `local_hard_tanh_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_tanh_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

**Native result:** `void`.

**Call shape [`local_hard_tanh_q15`](../ml.lm2#L5916):**

```lm2
ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1361)

Source: [nnom_local_q15.c:1357](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1357) · [nnom_local.h:891](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_tanh_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L891)


<a id="method-capi_cfb7cef443388be2"></a>
## `local_hard_tanh_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_tanh_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

**Native result:** `void`.

**Call shape [`local_hard_tanh_q7`](../ml.lm2#L6076):**

```lm2
ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1387)

Source: [nnom_local.c:1383](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1383) · [nnom_local.h:415](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L415) · [nnom_local.h:419](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L419)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_hard_tanh_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L419)


<a id="method-capi_b2ed661f65366bdc"></a>
## `local_leaky_relu_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `alpha` | `q7_t` | Negative-branch slope encoded with seven fractional bits. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_leaky_relu_q15 ( q15_t * data , q7_t alpha , uint32_t size )
```

alpha in q7 format with dec_bit=7

**Native result:** `void`.

**Call shape [`local_leaky_relu_q15`](../ml.lm2#L5829):**

```lm2
ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1409)

Source: [nnom_local_q15.c:1408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1408) · [nnom_local.h:893](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_leaky_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L893)


<a id="method-capi_dc063375ee6308c8"></a>
## `local_leaky_relu_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `alpha` | `q7_t` | Negative-branch slope encoded with seven fractional bits. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_leaky_relu_q7 ( q7_t * data , q7_t alpha , uint32_t size )
```

leaky relu

alpha in q7 format with dec_bit=7

**Native result:** `void`.

**Call shape [`local_leaky_relu_q7`](../ml.lm2#L6004):**

```lm2
ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1505)

Source: [nnom_local.c:1504](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1504) · [nnom_local.h:402](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L402) · [nnom_local.h:403](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L403)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_leaky_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L403)


<a id="method-capi_408d82f162886641"></a>
## `local_maxpool_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q15_CHW`](../ml.lm2#L4786):**

```lm2
ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-156)

Source: [nnom_local.h:574](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574) · [nnom_local.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L574) · [nnom_local.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L586) · [nnom_local.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L577) · [nnom_local.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L575) · [nnom_local.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L576) · [nnom_local.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L584) · [nnom_local.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L585) · [nnom_local.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L578) · [nnom_local.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L579) · [nnom_local.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L580) · [nnom_local.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L581) · [nnom_local.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L582) · [nnom_local.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L583)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L574)


<a id="method-capi_f443cabe83bb9114"></a>
## `local_maxpool_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q15_HWC`](../ml.lm2#L4804):**

```lm2
ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-112)

Source: [nnom_local.h:559](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559) · [nnom_local.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L559) · [nnom_local.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L571) · [nnom_local.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L562) · [nnom_local.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L560) · [nnom_local.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L561) · [nnom_local.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L569) · [nnom_local.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L570) · [nnom_local.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L563) · [nnom_local.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L564) · [nnom_local.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L565) · [nnom_local.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L566) · [nnom_local.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L567) · [nnom_local.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L568)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L559)


<a id="method-capi_4ffc1ce146e3a577"></a>
## `local_maxpool_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q7_CHW`](../ml.lm2#L5204):**

```lm2
ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-158)

Source: [nnom_local.h:115](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115) · [nnom_local.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L115) · [nnom_local.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L127) · [nnom_local.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L118) · [nnom_local.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L116) · [nnom_local.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L117) · [nnom_local.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L125) · [nnom_local.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L126) · [nnom_local.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L119) · [nnom_local.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L120) · [nnom_local.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L121) · [nnom_local.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L122) · [nnom_local.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L123) · [nnom_local.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L124)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L115)


<a id="method-capi_4adb7d56989960f2"></a>
## `local_maxpool_q7_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

modified from CMSIS-NN test_ref

**Native result:** `void`.

**Call shape [`local_maxpool_q7_HWC`](../ml.lm2#L5223):**

```lm2
ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-114)

Source: [nnom_local.h:99](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L99) · [nnom_local.h:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100) · [nnom_local.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L100) · [nnom_local.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L112) · [nnom_local.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L103) · [nnom_local.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L101) · [nnom_local.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L102) · [nnom_local.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L110) · [nnom_local.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L111) · [nnom_local.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L104) · [nnom_local.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L105) · [nnom_local.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L106) · [nnom_local.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L107) · [nnom_local.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L108) · [nnom_local.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L109)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom: local_maxpool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L100)


<a id="method-capi_ab994b9a68ea22f5"></a>
## `local_mult_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q15_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q15_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q15_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_mult_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

matrix ops q15

**Native result:** `void`.

**Call shape [`local_mult_q15`](../ml.lm2#L5857):**

```lm2
ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1481)

Source: [nnom_local_q15.c:1480](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1480) · [nnom_local.h:871](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_mult_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L871)


<a id="method-capi_12671a65615b7f43"></a>
## `local_mult_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q7_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q7_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q7_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_mult_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

matrix ops

**Native result:** `void`.

**Call shape [`local_mult_q7`](../ml.lm2#L6032):**

```lm2
ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1537)

Source: [nnom_local.c:1536](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1536) · [nnom_local.h:421](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L421) · [nnom_local.h:422](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L422)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_mult_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L422)


<a id="method-capi_c3de18ac2dffebc1"></a>
## `local_multiple_add_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q15_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const_int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q15_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_add_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

matrix operation Q15

**Native result:** `void`.

**Call shape [`local_multiple_add_q15`](../ml.lm2#L5779):**

```lm2
ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1527)

Source: [nnom_local.h:852](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L852) · [nnom_local.h:853](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_add_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L853)


<a id="method-capi_e400495a2f4b932d"></a>
## `local_multiple_add_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q7_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const_int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q7_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_add_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

take multiple blocks (>2) as input

**Native result:** `void`.

**Call shape [`local_multiple_add_q7`](../ml.lm2#L5954):**

```lm2
ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1584)

Source: [nnom_local.h:430](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L430) · [nnom_local.h:431](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_add_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L431)


<a id="method-capi_7b41d6f7cb8a8d1a"></a>
## `local_multiple_mult_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q15_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const_int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q15_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_mult_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_mult_q15`](../ml.lm2#L5788):**

```lm2
ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1545)

Source: [nnom_local.h:859](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_mult_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L859)


<a id="method-capi_26ca8bca21f5b1b0"></a>
## `local_multiple_mult_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q7_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const_int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q7_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_mult_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_mult_q7`](../ml.lm2#L5963):**

```lm2
ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1602)

Source: [nnom_local.h:437](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_mult_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L437)


<a id="method-capi_a95edd4ff8d33653"></a>
## `local_multiple_sub_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q15_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const_int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q15_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_sub_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_sub_q15`](../ml.lm2#L5797):**

```lm2
ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1563)

Source: [nnom_local.h:865](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_sub_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L865)


<a id="method-capi_5a6a737658dea3b3"></a>
## `local_multiple_sub_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q7_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const_int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q7_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_sub_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_sub_q7`](../ml.lm2#L5972):**

```lm2
ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1620)

Source: [nnom_local.h:443](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_multiple_sub_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L443)


<a id="method-capi_af565c87001dd118"></a>
## `local_q15_to_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_q15_t` | Source fixed-point vector to convert to the other storage width. † |
| `des` | `@q7_t` | Destination vector for the converted fixed-point values. † |
| `shift` | `uint32_t` | Right-shift bit count before narrowing each value to q7. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_q15_to_q7 ( const q15_t * src , q7_t * des , uint32_t shift , uint32_t size )
```

q15 shift to q7

right shift q15 to q7

**Native result:** `void`.

**Call shape [`local_q15_to_q7`](../ml.lm2#L5112):**

```lm2
ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1680)

Source: [nnom_local.c:1679](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local.c#L1679) · [nnom_local.h:883](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L883) · [nnom_local.h:884](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L884)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_q15_to_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L884)


<a id="method-capi_909686fa87dd70c8"></a>
## `local_q7_to_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_q7_t` | Source fixed-point vector to convert to the other storage width. † |
| `des` | `@q15_t` | Destination vector for the converted fixed-point values. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_q7_to_q15 ( const q7_t * src , q15_t * des , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_q7_to_q15`](../ml.lm2#L5604):**

```lm2
ml\nnom\local_q7_to_q15(input_src input_des input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1659)

Source: [nnom_local.h:881](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_q7_to_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L881)


<a id="method-capi_6a90022faed36907"></a>
## `local_q7_to_q15_no_shift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_q7_t` | Source fixed-point vector to convert to the other storage width. † |
| `des` | `@q15_t` | Destination vector for the converted fixed-point values. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_q7_to_q15_no_shift ( const q7_t * src , q15_t * des , uint32_t size )
```

Convert Q7 to Q15

**Native result:** `void`.

**Call shape [`local_q7_to_q15_no_shift`](../ml.lm2#L5612):**

```lm2
ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1639)

Source: [nnom_local.h:879](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L879) · [nnom_local.h:880](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_q7_to_q15_no_shift](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L880)


<a id="method-capi_4ead1e2c9459960c"></a>
## `local_relu_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_relu_q15 ( q15_t * data , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_relu_q15`](../ml.lm2#L5894):**

```lm2
ml\nnom\local_relu_q15(input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1397)

Source: [nnom_local.h:892](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_relu_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L892)


<a id="method-capi_b200530f3662577b"></a>
## `local_relu_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_relu_q7 ( q7_t * data , uint32_t size )
```

relu

**Native result:** `void`.

**Call shape [`local_relu_q7`](../ml.lm2#L6054):**

```lm2
ml\nnom\local_relu_q7(input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1493)

Source: [nnom_local.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L399) · [nnom_local.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Repository: nnom: local_relu_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L400)


<a id="method-capi_65b0a0ed56fddd45"></a>
## `local_sigmoid_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `int_width` | `uint16_t` | Integer-bit width of the activation input used to scale the lookup-table index. † |

```c
void local_sigmoid_q15 ( q15_t * data , uint32_t size , uint16_t int_width )
```

**Native result:** `void`.

**Call shape [`local_sigmoid_q15`](../ml.lm2#L5929):**

```lm2
ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1470)

Source: [nnom_local.h:895](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sigmoid_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L895)


<a id="method-capi_adc607277fd0289a"></a>
## `local_sigmoid_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `int_width` | `int16_t` | Integer-bit width of the activation input used to scale the lookup-table index. † |

```c
void local_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

sigmoid

**Native result:** `void`.

**Call shape [`local_sigmoid_q7`](../ml.lm2#L6089):**

```lm2
ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1423)

Source: [nnom_local.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L393) · [nnom_local.h:394](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sigmoid_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L394)


<a id="method-capi_542cee777b1c4e32"></a>
## `local_softmax_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vec_in` | `@const_q15_t` | Input score vector for fixed-point softmax. † |
| `dim_vec` | `const_uint16_t` | Number of scores and output classes in the vector. † |
| `p_out` | `@q15_t` | Destination for quantized softmax output values. † |

```c
void local_softmax_q15 ( const q15_t * vec_in , const uint16_t dim_vec , q15_t * p_out )
```

This softmax is a copy from ARM CMSIS implimentation as it was efficient and written in pure-C. original implementation: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

**Native result:** `void`.

**Call shape [`local_softmax_q15`](../ml.lm2#L5028):**

```lm2
ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1277)

Source: [nnom_local_q15.c:1275](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/backends/nnom_local_q15.c#L1275) · [nnom_local.h:889](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_softmax_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L889)


<a id="method-capi_c02dcdd3d953a14c"></a>
## `local_softmax_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vec_in` | `@const_q7_t` | Input score vector for fixed-point softmax. † |
| `dim_vec` | `const_uint32_t` | Number of scores and output classes in the vector. † |
| `p_out` | `@q7_t` | Destination for quantized softmax output values. † |

```c
void local_softmax_q7 ( const q7_t * vec_in , const uint32_t dim_vec , q7_t * p_out )
```

**Native result:** `void`.

**Call shape [`local_softmax_q7`](../ml.lm2#L5522):**

```lm2
ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1300)

Source: [nnom_local.h:391](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_softmax_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L391)


<a id="method-capi_194e08b040fb2252"></a>
## `local_sub_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q15_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q15_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q15_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_sub_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

sub

**Native result:** `void`.

**Call shape [`local_sub_q15`](../ml.lm2#L5867):**

```lm2
ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1511)

Source: [nnom_local.h:876](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L876) · [nnom_local.h:877](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sub_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L877)


<a id="method-capi_8674fc489d694411"></a>
## `local_sub_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q7_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q7_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q7_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const_uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_sub_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

sub

**Native result:** `void`.

**Call shape [`local_sub_q7`](../ml.lm2#L6042):**

```lm2
ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1567)

Source: [nnom_local.h:427](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L427) · [nnom_local.h:428](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sub_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L428)


<a id="method-capi_40b437190c6ce622"></a>
## `local_sumpool_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `output_shift` | `const_uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q15_CHW`](../ml.lm2#L4691):**

```lm2
ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-277)

Source: [nnom_local.h:605](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605) · [nnom_local.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L605) · [nnom_local.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L618) · [nnom_local.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L608) · [nnom_local.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L606) · [nnom_local.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L607) · [nnom_local.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L615) · [nnom_local.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L616) · [nnom_local.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L609) · [nnom_local.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L610) · [nnom_local.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L617) · [nnom_local.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L611) · [nnom_local.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L612) · [nnom_local.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L613) · [nnom_local.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L614)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L605)


<a id="method-capi_7a90846fde5fd2d4"></a>
## `local_sumpool_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `output_shift` | `const_uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q15_HWC`](../ml.lm2#L4710):**

```lm2
ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-203)

Source: [nnom_local.h:589](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589) · [nnom_local.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L589) · [nnom_local.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L602) · [nnom_local.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L592) · [nnom_local.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L590) · [nnom_local.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L591) · [nnom_local.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L599) · [nnom_local.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L600) · [nnom_local.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L593) · [nnom_local.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L594) · [nnom_local.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L601) · [nnom_local.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L595) · [nnom_local.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L596) · [nnom_local.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L597) · [nnom_local.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L598)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L589)


<a id="method-capi_fc4cd25a95722229"></a>
## `local_sumpool_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q7_CHW`](../ml.lm2#L5241):**

```lm2
ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-279)

Source: [nnom_local.h:145](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145) · [nnom_local.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L145) · [nnom_local.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L157) · [nnom_local.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L148) · [nnom_local.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L146) · [nnom_local.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L147) · [nnom_local.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L155) · [nnom_local.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L156) · [nnom_local.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L149) · [nnom_local.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L150) · [nnom_local.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L151) · [nnom_local.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L152) · [nnom_local.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L153) · [nnom_local.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L154)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L145)


<a id="method-capi_b060a1ac8c5c4e8b"></a>
## `local_sumpool_q7_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `padding_x` | `const_uint16_t` | padding sizes |
| `padding_y` | `const_uint16_t` | padding sizes |
| `stride_x` | `const_uint16_t` | stride |
| `stride_y` | `const_uint16_t` | stride |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q7_HWC`](../ml.lm2#L5259):**

```lm2
ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-206)

Source: [nnom_local.h:130](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130) · [nnom_local.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L130) · [nnom_local.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L142) · [nnom_local.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L133) · [nnom_local.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L131) · [nnom_local.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L132) · [nnom_local.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L140) · [nnom_local.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L141) · [nnom_local.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L134) · [nnom_local.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L135) · [nnom_local.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L136) · [nnom_local.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L137) · [nnom_local.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L138) · [nnom_local.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L139)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_sumpool_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L130)


<a id="method-capi_847018e101398e20"></a>
## `local_tanh_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `int_width` | `uint16_t` | Integer-bit width of the activation input used to scale the lookup-table index. † |

```c
void local_tanh_q15 ( q15_t * data , uint32_t size , uint16_t int_width )
```

**Native result:** `void`.

**Call shape [`local_tanh_q15`](../ml.lm2#L5936):**

```lm2
ml\nnom\local_tanh_q15(input_data input_size input_int_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1475)

Source: [nnom_local.h:896](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_tanh_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L896)


<a id="method-capi_06fc2f1eed57e910"></a>
## `local_tanh_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `int_width` | `int16_t` | Integer-bit width of the activation input used to scale the lookup-table index. † |

```c
void local_tanh_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

tanh

**Native result:** `void`.

**Call shape [`local_tanh_q7`](../ml.lm2#L6097):**

```lm2
ml\nnom\local_tanh_q7(input_data input_size input_int_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1456)

Source: [nnom_local.h:396](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L396) · [nnom_local.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_tanh_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L397)


<a id="method-capi_5175b80c9264e0ba"></a>
## `local_up_sampling_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q15_CHW`](../ml.lm2#L4737):**

```lm2
ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-386)

Source: [nnom_local.h:632](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632) · [nnom_local.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L632) · [nnom_local.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L640) · [nnom_local.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L635) · [nnom_local.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L633) · [nnom_local.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L634) · [nnom_local.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L638) · [nnom_local.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L639) · [nnom_local.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L636) · [nnom_local.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L637)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q15_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L632)


<a id="method-capi_cf06dbd33f931166"></a>
## `local_up_sampling_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q15_HWC`](../ml.lm2#L4751):**

```lm2
ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-354)

Source: [nnom_local.h:621](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621) · [nnom_local.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L621) · [nnom_local.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L629) · [nnom_local.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L624) · [nnom_local.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L622) · [nnom_local.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L623) · [nnom_local.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L627) · [nnom_local.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L628) · [nnom_local.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L625) · [nnom_local.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L626)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q15_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L621)


<a id="method-capi_b8aac59256ded00d"></a>
## `local_up_sampling_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q7_CHW`](../ml.lm2#L5286):**

```lm2
ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-387)

Source: [nnom_local.h:172](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172) · [nnom_local.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L172) · [nnom_local.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L395) · [nnom_local.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L175) · [nnom_local.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L173) · [nnom_local.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L174) · [nnom_local.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L178) · [nnom_local.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L179) · [nnom_local.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L176) · [nnom_local.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L177)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q7_CHW](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L172)


<a id="method-capi_681bd15372495969"></a>
## `local_up_sampling_q7_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const_uint16_t` | input image dimension y or H |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `dim_kernel_x` | `const_uint16_t` | window kernel size |
| `dim_kernel_y` | `const_uint16_t` | window kernel size |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const_uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

customised up sample pooling

**Native result:** `void`.

**Call shape [`local_up_sampling_q7_HWC`](../ml.lm2#L5301):**

```lm2
ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-355)

Source: [nnom_local.h:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L160) · [nnom_local.h:161](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161) · [nnom_local.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L161) · [nnom_local.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/src/backends/nnom_local.c#L363) · [nnom_local.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L164) · [nnom_local.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L162) · [nnom_local.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L163) · [nnom_local.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L167) · [nnom_local.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L168) · [nnom_local.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L165) · [nnom_local.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L166)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_up_sampling_q7_HWC](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L161)


<a id="method-capi_e5f9854b4ca84c6a"></a>
## `local_zero_padding_CHW_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_CHW_q15`](../ml.lm2#L4863):**

```lm2
ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-909)

Source: [nnom_local.h:776](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776) · [nnom_local.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L776) · [nnom_local.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L784) · [nnom_local.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L779) · [nnom_local.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L777) · [nnom_local.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L778) · [nnom_local.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L785) · [nnom_local.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L781) · [nnom_local.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L782) · [nnom_local.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L783) · [nnom_local.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L780)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_CHW_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L776)


<a id="method-capi_4c50973bce36f336"></a>
## `local_zero_padding_CHW_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_CHW_q7`](../ml.lm2#L5360):**

```lm2
ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-908)

Source: [nnom_local.h:317](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317) · [nnom_local.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L317) · [nnom_local.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L325) · [nnom_local.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L320) · [nnom_local.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L318) · [nnom_local.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L319) · [nnom_local.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L326) · [nnom_local.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L322) · [nnom_local.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L323) · [nnom_local.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L324) · [nnom_local.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L321)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_CHW_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L317)


<a id="method-capi_443afb356b10bdfc"></a>
## `local_zero_padding_HWC_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q15_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_HWC_q15`](../ml.lm2#L4878):**

```lm2
ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local_q15.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-869)

Source: [nnom_local.h:764](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764) · [nnom_local.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L764) · [nnom_local.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L772) · [nnom_local.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L767) · [nnom_local.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L765) · [nnom_local.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L766) · [nnom_local.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L773) · [nnom_local.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L769) · [nnom_local.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L770) · [nnom_local.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L771) · [nnom_local.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L768)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_HWC_q15](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L764)


<a id="method-capi_630f6b16dab37e85"></a>
## `local_zero_padding_HWC_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `@const_q7_t` | input image |
| `dim_im_in_x` | `const_uint16_t` | input image dimention x |
| `dim_im_in_y` | `const_uint16_t` | input image dimention y |
| `ch_im_in` | `const_uint16_t` | number of input image channels |
| `padding_top` | `const_uint16_t` | padding sizes y |
| `padding_bottom` | `const_uint16_t` | padding sizes y |
| `padding_left` | `const_uint16_t` | padding sizes x |
| `padding_right` | `const_uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const_uint16_t` | output image dimension x |
| `dim_im_out_y` | `const_uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_HWC_q7`](../ml.lm2#L5375):**

```lm2
ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_local.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-868)

Source: [nnom_local.h:305](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305) · [nnom_local.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L305) · [nnom_local.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L313) · [nnom_local.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L308) · [nnom_local.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L306) · [nnom_local.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L307) · [nnom_local.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L314) · [nnom_local.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L310) · [nnom_local.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L311) · [nnom_local.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L312) · [nnom_local.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nnom/inc/nnom_local.h#L309)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: local_zero_padding_HWC_q7](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_local.h#L305)


<a id="method-capi_f44b3b92028ee8aa"></a>
## `lstm_cell_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_free ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`lstm_cell_free`](../ml.lm2#L7156):**

```lm2
ml\nnom\lstm_cell_free(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_lstm_cell.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-57)

Source: [nnom_lstm_cell.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L56)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bce640b5ca2ea43a"></a>
## `lstm_cell_q7_q15_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_q7_q15_build ( nnom_rnn_cell_t * cell )
```

the state buffer and computational buffer shape of the cell

**Native result:** `nnom_status_t`.

**Call shape [`lstm_cell_q7_q15_build`](../ml.lm2#L7162):**

```lm2
ml\nnom\lstm_cell_q7_q15_build(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_lstm_cell.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-87)

Source: [nnom_lstm_cell.c:86](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L86) · [nnom_lstm_cell.h:57](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L57)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_44b0f0afab157e7f"></a>
## `lstm_cell_q7_q15_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_q7_q15_run ( nnom_rnn_cell_t * cell )
```

Q7 input output Q7 weights Q15 states and intermediate buffer

**Native result:** `nnom_status_t`.

**Call shape [`lstm_cell_q7_q15_run`](../ml.lm2#L7168):**

```lm2
ml\nnom\lstm_cell_q7_q15_run(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [nnom_lstm_cell.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-121) · [nnom_lstm_cell.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-230)

Source: [nnom_lstm_cell.c:118](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L118) · [nnom_lstm_cell.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L58)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_235e70255d7117bf"></a>
## `lstm_cell_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_lstm_cell_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * lstm_cell_s ( const nnom_lstm_cell_config_t * config )
```

LSTM

LSTM RNN
unit = output shape
type of activation

**Native result:** `nnom_rnn_cell_t *`.

**Call shape [`lstm_cell_s`](../ml.lm2#L6633):**

```lm2
ml\nnom\lstm_cell_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_lstm_cell.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-30)

Source: [nnom_lstm_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_lstm_cell.c#L27) · [nnom_lstm_cell.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L53) · [nnom_lstm_cell.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_lstm_cell.h#L54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a220b2beb5d5ba6c"></a>
## `maxpool_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t maxpool_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`maxpool_build`](../ml.lm2#L6952):**

```lm2
ml\nnom\maxpool_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_maxpool.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-101)

Source: [nnom_maxpool.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L51) · [nnom_maxpool.h:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L52)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a5a2f23e1621dee7"></a>
## `maxpool_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t maxpool_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`maxpool_run`](../ml.lm2#L6957):**

```lm2
ml\nnom\maxpool_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_maxpool.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-134)

Source: [nnom_maxpool.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0b65c94c7823725a"></a>
## `maxpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * maxpool_s ( const nnom_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`maxpool_s`](../ml.lm2#L6671):**

```lm2
ml\nnom\maxpool_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_maxpool.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-27)

Source: [nnom_maxpool.h:55](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L55) · [nnom_maxpool.h:56](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_maxpool.h#L56)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6f9957fd5ab7ac5b"></a>
## `model_compile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |
| `input` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |
| `output` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t model_compile ( nnom_model_t * m , nnom_layer_t * input , nnom_layer_t * output )
```

compile as functional model

a compiler can be use for both sequencial / functional model.
the output layer is optional only when the model is single output model
in this case, if output = NULL, the compile can find it by its own.

**Native result:** `nnom_status_t`.

**Call shape [`model_compile`](../ml.lm2#L5673):**

```lm2
ml\nnom\model_compile(input_m input_input input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-923)

Source: [nnom.c:920](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L920) · [nnom.h:395](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L395) · [nnom.h:396](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L396)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_compile](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L396)


<a id="method-capi_4189e7286b35f95d"></a>
## `model_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

```c
void model_delete ( nnom_model_t * m )
```

delete model.

**Native result:** `void`.

**Call shape [`model_delete`](../ml.lm2#L7080):**

```lm2
ml\nnom\model_delete(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-374)

Source: [nnom.h:399](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L399) · [nnom.h:400](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_delete](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L400)


<a id="method-capi_1c37a8f442aa98db"></a>
## `model_delete_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

```c
void model_delete_callback ( nnom_model_t * m )
```

delete callback.

**Native result:** `void`.

**Call shape [`model_delete_callback`](../ml.lm2#L7086):**

```lm2
ml\nnom\model_delete_callback(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1086)

Source: [nnom.c:1085](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1085) · [nnom.h:408](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L408) · [nnom.h:409](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L409)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_delete_callback](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L409)


<a id="method-capi_4af639a35d49546d"></a>
## `model_io_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

```c
void model_io_format ( nnom_model_t * m )
```

**Native result:** `void`.

**Call shape [`model_io_format`](../ml.lm2#L7091):**

```lm2
ml\nnom\model_io_format(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-376)

Source: [nnom_utils.h:85](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L85)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bfc2dba0cdc0c6c2"></a>
## `model_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t model_run ( nnom_model_t * m )
```

run a prediction

run all layers.

**Native result:** `nnom_status_t`.

**Call shape [`model_run`](../ml.lm2#L7065):**

```lm2
ml\nnom\model_run(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1070)

Source: [nnom.c:1069](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1069) · [nnom.h:397](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L397) · [nnom.h:398](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L398)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_run](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L398)


<a id="method-capi_cfe9fa3a0141f2d4"></a>
## `model_set_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |
| `layer_callback` | `model_set_callback_layer_callback_callback` | Callback invoked with the model and current layer during model execution. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t model_set_callback ( nnom_model_t * m , nnom_status_t ( * layer_callback ) ( nnom_model_t * m , nnom_layer_t * layer ) )
```

callback, called after each layer has finished the calculation. this callback must return NN_SUCCESS for continually run the model. otherwise, model will be returned with the ERROR code. this function return NN_LENGTH_ERROR if the callback is already set to other.

callback, called after each layer has finished the calculation.

**Native result:** `nnom_status_t`.

**Call shape [`model_set_callback`](../ml.lm2#L5640):**

```lm2
ml\nnom\model_set_callback(input_m input_layer_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1076)

Source: [nnom.c:1075](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L1075) · [nnom.h:404](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L404) · [nnom.h:407](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L407)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: model_set_callback](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L407)


<a id="method-capi_32bbf2f276fc0b62"></a>
## `model_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

```c
void model_stat ( nnom_model_t * m )
```

**Native result:** `void`.

**Call shape [`model_stat`](../ml.lm2#L7096):**

```lm2
ml\nnom\model_stat(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-338)

Source: [nnom_utils.h:83](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L83)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a827a95ea21df106"></a>
## `mult_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t mult_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`mult_run`](../ml.lm2#L6962):**

```lm2
ml\nnom\mult_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-209)

Source: [nnom_matrix.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L49)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ed91d9abe44bc978"></a>
## `mult_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_matrix_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * mult_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`mult_s`](../ml.lm2#L6649):**

```lm2
ml\nnom\mult_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-46)

Source: [nnom_matrix.h:54](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L54)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_498bf0d217341b38"></a>
## `new_model`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

**LMX result type:** `@nnom_model_t`.

```c
nnom_model_t * new_model ( nnom_model_t * m )
```

Model APIs create or init a model

when model=NULL, it create a new sequential model

**Native result:** `nnom_model_t *`.

**Call shape [`new_model`](../ml.lm2#L7055):**

```lm2
ml\nnom\new_model(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-271)

Source: [nnom.c:270](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L270) · [nnom.h:390](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L390) · [nnom.h:392](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L392)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: new_model](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L392)


<a id="method-capi_a64702b7b31e4b9e"></a>
## `new_tensor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `nnom_qtype_t` | Per-tensor or per-axis quantization mode controlling the scale/offset arrays. † |
| `num_dim` | `uint32_t` | Number of dimensions allocated in the tensor shape. † |
| `num_channel` | `uint32_t` | Number of channels used to size per-axis quantization metadata. † |

**LMX result type:** `@nnom_tensor_t`.

```c
nnom_tensor_t * new_tensor ( nnom_qtype_t type , uint32_t num_dim , uint32_t num_channel )
```

initialise/create new tensor

**Native result:** `nnom_tensor_t *`.

**Call shape [`new_tensor`](../ml.lm2#L4591):**

```lm2
ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-53)

Source: [nnom_tensor.c:52](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L52) · [nnom_tensor.h:25](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L25)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b0bda159d97e663a"></a>
## `nnom_alignto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `size_t` | Size or offset rounded up to the requested alignment boundary. † |
| `alignment` | `uint32_t` | Alignment boundary used when rounding the value upward. † |

**LMX result type:** `size_t`.

```c
size_t nnom_alignto ( size_t value , uint32_t alignment )
```

utils

**Native result:** `size_t`.

**Call shape [`nnom_alignto`](../ml.lm2#L6125):**

```lm2
ml\nnom\nnom_alignto(input_value input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-90)

Source: [nnom.h:379](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L379) · [nnom.h:380](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_alignto](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L380)


<a id="method-capi_0f1704c0b0e1a48c"></a>
## `nnom_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Allocation previously obtained through NNoM memory management. † |

```c
void nnom_free ( void * p )
```

**Native result:** `void`.

**Call shape [`nnom_free`](../ml.lm2#L6495):**

```lm2
ml\nnom\nnom_free(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-55)

Source: [nnom.h:337](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_free](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L337)


<a id="method-capi_eccb218bda9e84a6"></a>
## `nnom_hook_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hook` | `@nnom_layer_hook_t` | Linked layer-hook list whose connections are counted. † |

**LMX result type:** `size_t`.

```c
size_t nnom_hook_length ( nnom_layer_hook_t * hook )
```

return the length of the hook lists

**Native result:** `size_t`.

**Call shape [`nnom_hook_length`](../ml.lm2#L6774):**

```lm2
ml\nnom\nnom_hook_length(input_hook)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-471)

Source: [nnom.c:470](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L470) · [nnom.h:382](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_hook_length](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L382)


<a id="method-capi_7a49946b58b65c95"></a>
## `nnom_io_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `io` | `@nnom_layer_io_t` | Input/output connection chain used to append or count auxiliary connections. † |

**LMX result type:** `size_t`.

```c
size_t nnom_io_length ( nnom_layer_io_t * io )
```

return the length of the io lists

**Native result:** `size_t`.

**Call shape [`nnom_io_length`](../ml.lm2#L6785):**

```lm2
ml\nnom\nnom_io_length(input_io)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-457)

Source: [nnom.c:456](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L456) · [nnom.h:381](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_io_length](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L381)


<a id="method-capi_cf61a397c316f11c"></a>
## `nnom_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes requested or provided for the NNoM memory arena. † |

**LMX result type:** `@`.

```c
void * nnom_malloc ( size_t size )
```

**Native result:** `void *`.

**Call shape [`nnom_malloc`](../ml.lm2#L7293):**

```lm2
ml\nnom\nnom_malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-36)

Source: [nnom.h:336](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_malloc](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L336)


<a id="method-capi_3074294852097c20"></a>
## `nnom_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes requested or provided for the NNoM memory arena. † |

**LMX result type:** `@`.

```c
void * nnom_mem ( size_t size )
```

memory (malloc + memeset 0)

**Native result:** `void *`.

**Call shape [`nnom_mem`](../ml.lm2#L7299):**

```lm2
ml\nnom\nnom_mem(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-58)

Source: [nnom.h:384](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L384) · [nnom.h:385](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_mem](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L385)


<a id="method-capi_efba9a4bb5a511cf"></a>
## `nnom_mem_stat`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t nnom_mem_stat ( void )
```

get how much memory has been taken

**Native result:** `size_t`.

**Call shape [`nnom_mem_stat`](../ml.lm2#L6466):**

```lm2
ml\nnom\nnom_mem_stat()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [nnom.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-70)

Source: [nnom.h:387](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L387) · [nnom.h:388](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_mem_stat](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L388)


<a id="method-capi_9bb8b97fe73956c4"></a>
## `nnom_predict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |
| `label` | `@uint32_t` | Receives the class index selected by the network output. † |
| `prob` | `@float` | Receives the selected output score converted to floating-point probability. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t nnom_predict ( nnom_model_t * m , uint32_t * label , float * prob )
```

-------------------------------

stand alone prediction API
this api test one set of data, return the prediction
return the predicted label
return NN_ARGUMENT_ERROR if parameter error

stand alone prediction API
this api test one set of data, return the prediction

**Native result:** `nnom_status_t`.

**Call shape [`nnom_predict`](../ml.lm2#L5688):**

```lm2
ml\nnom\nnom_predict(input_m input_label input_prob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-258)

Source: [nnom_utils.c:256](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L256) · [nnom_utils.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L75) · [nnom_utils.h:81](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L81)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6f2c772ed5a15183"></a>
## `nnom_set_static_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@` | Caller-provided memory arena used by the static allocator. † |
| `size` | `size_t` | Number of bytes requested or provided for the NNoM memory arena. † |

```c
void nnom_set_static_buf ( void * buf , size_t size )
```

local static functions when libc is not available

**Native result:** `void`.

**Call shape [`nnom_set_static_buf`](../ml.lm2#L4616):**

```lm2
ml\nnom\nnom_set_static_buf(input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-30)

Source: [nnom.h:333](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L333) · [nnom.h:335](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: nnom_set_static_buf](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L335)


<a id="method-capi_f75e4129521a3dce"></a>
## `output_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t output_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call form `output_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [nnom_output.h:31](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L31) · [nnom_output.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a9a3ade886a2bd94"></a>
## `output_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t output_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`output_run`](../ml.lm2#L6967):**

```lm2
ml\nnom\output_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_output.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-51)

Source: [nnom_output.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ecbc3275ff6b24d8"></a>
## `output_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_io_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * output_s ( const nnom_io_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`output_s`](../ml.lm2#L6611):**

```lm2
ml\nnom\output_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_output.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-23)

Source: [nnom_output.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L35) · [nnom_output.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_output.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b25a2c00478f9bf8"></a>
## `prediction_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |
| `buf_prediction` | `@int8_t` | Model output buffer containing the quantized class scores, normally the final softmax output. † |
| `label_num` | `size_t` | Number of classification labels and output scores. † |
| `top_k_size` | `size_t` | Number of top-k ranks to accumulate in evaluation statistics. † |

**LMX result type:** `@nnom_predict_t`.

```c
nnom_predict_t * prediction_create ( nnom_model_t * m , int8_t * buf_prediction , size_t label_num , size_t top_k_size )
```

create a prediction input model, the buf pointer to the softwmax output (Temporary, this can be extract from model) the size of softmax output (the num of lable) the top k that wants to record.

**Native result:** `nnom_predict_t *`.

**Call shape [`prediction_create`](../ml.lm2#L5658):**

```lm2
ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-64)

Source: [nnom_utils.c:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L60) · [nnom_utils.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L47) · [nnom_utils.h:51](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L51)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_212adfbffe9e46c0"></a>
## `prediction_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_delete ( nnom_predict_t * pre )
```

free all resources

**Native result:** `void`.

**Call shape [`prediction_delete`](../ml.lm2#L7106):**

```lm2
ml\nnom\prediction_delete(input_pre)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-173)

Source: [nnom_utils.h:63](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L63) · [nnom_utils.h:64](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L64)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3089477e869b9d37"></a>
## `prediction_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_end ( nnom_predict_t * pre )
```

to mark prediction finished

**Native result:** `void`.

**Call shape [`prediction_end`](../ml.lm2#L7112):**

```lm2
ml\nnom\prediction_end(input_pre)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-166)

Source: [nnom_utils.h:60](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L60) · [nnom_utils.h:61](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L61)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_184b12dbf19edc84"></a>
## `prediction_matrix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_matrix ( nnom_predict_t * pre )
```

print matrix

**Native result:** `void`.

**Call shape [`prediction_matrix`](../ml.lm2#L7118):**

```lm2
ml\nnom\prediction_matrix(input_pre)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-178)

Source: [nnom_utils.h:66](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L66) · [nnom_utils.h:67](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L67)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9d79686e9c412ecd"></a>
## `prediction_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |
| `true_label` | `uint32_t` | Known class index of the current sample used to update accuracy statistics. † |
| `predict_label` | `@uint32_t` | Receives the class index selected by the network output. † |
| `prob` | `@float` | Receives the selected output score converted to floating-point probability. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t prediction_run ( nnom_predict_t * pre , uint32_t true_label , uint32_t * predict_label , float * prob )
```

after a new data is set in input feed data to prediction input the current label, (range from 0 to total number of label -1) (the current input data should be set by user manully to the input buffer of the model.)

**Native result:** `nnom_status_t`.

**Call shape [`prediction_run`](../ml.lm2#L5706):**

```lm2
ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-88)

Source: [nnom_utils.c:84](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L84) · [nnom_utils.h:58](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L58)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_046bd9d5bc5d9112"></a>
## `prediction_summary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_summary ( nnom_predict_t * pre )
```

this function is to print sumarry

**Native result:** `void`.

**Call shape [`prediction_summary`](../ml.lm2#L7124):**

```lm2
ml\nnom\prediction_summary(input_pre)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-227)

Source: [nnom_utils.c:226](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L226) · [nnom_utils.h:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L72) · [nnom_utils.h:73](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L73)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab902d08ea3043b2"></a>
## `prediction_top_k`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_top_k ( nnom_predict_t * pre )
```

print top-k

top-k

**Native result:** `void`.

**Call shape [`prediction_top_k`](../ml.lm2#L7130):**

```lm2
ml\nnom\prediction_top_k(input_pre)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_utils.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-209)

Source: [nnom_utils.c:208](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_utils.c#L208) · [nnom_utils.h:69](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L69) · [nnom_utils.h:70](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_utils.h#L70)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_520f62a5e1aca955"></a>
## `reshape_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t reshape_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`reshape_build`](../ml.lm2#L6972):**

```lm2
ml\nnom\reshape_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_reshape.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-59)

Source: [nnom_reshape.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L46)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_c71e432e90c94d8a"></a>
## `reshape_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t reshape_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call form `reshape_free`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [nnom_reshape.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L47)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ee4259afcffc6d5c"></a>
## `reshape_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t reshape_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`reshape_run`](../ml.lm2#L6978):**

```lm2
ml\nnom\reshape_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_reshape.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-73)

Source: [nnom_reshape.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L44) · [nnom_reshape.h:45](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L45)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_be97084b8b6e6f7e"></a>
## `reshape_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_reshape_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * reshape_s ( const nnom_reshape_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`reshape_s`](../ml.lm2#L6688):**

```lm2
ml\nnom\reshape_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_reshape.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-23)

Source: [nnom_reshape.h:49](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L49) · [nnom_reshape.h:50](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_reshape.h#L50)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5fe943347f07293d"></a>
## `rnn_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t rnn_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`rnn_build`](../ml.lm2#L6983):**

```lm2
ml\nnom\rnn_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_rnn.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-85)

Source: [nnom_rnn.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L78)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5db5e62420f1d8c5"></a>
## `rnn_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t rnn_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`rnn_free`](../ml.lm2#L6988):**

```lm2
ml\nnom\rnn_free(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_rnn.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-72)

Source: [nnom_rnn.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L79)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9a63beb3031bf751"></a>
## `rnn_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t rnn_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`rnn_run`](../ml.lm2#L6993):**

```lm2
ml\nnom\rnn_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_rnn.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-135)

Source: [nnom_rnn.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L77)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3f3e7ecf1eef7dd3"></a>
## `rnn_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |
| `config` | `@const_nnom_rnn_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * rnn_s ( nnom_rnn_cell_t * cell , const nnom_rnn_config_t * config )
```

rnn layer

RNN

**Native result:** `nnom_layer_t *`.

**Call shape [`rnn_s`](../ml.lm2#L5719):**

```lm2
ml\nnom\rnn_s(input_cell input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_rnn.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-27)

Source: [nnom_rnn.c:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_rnn.c#L26) · [nnom_rnn.h:74](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L74) · [nnom_rnn.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_rnn.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_faa7662c5e79e3f4"></a>
## `sequencial_compile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sequencial_compile ( nnom_model_t * m )
```

compile as sequencial model

This is a simplified API for compile models with sequencial model only
this does not require specified Input / Output layers

**Native result:** `nnom_status_t`.

**Call shape [`sequencial_compile`](../ml.lm2#L7071):**

```lm2
ml\nnom\sequencial_compile(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-999)

Source: [nnom.c:997](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom.c#L997) · [nnom.h:393](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L393) · [nnom.h:394](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L394)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom: sequencial_compile](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom.h#L394)


<a id="method-capi_273b1942fcbf1f15"></a>
## `shape`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `size_t` | Vertical component of the tensor shape. † |
| `w` | `size_t` | Horizontal component of the tensor shape. † |
| `c` | `size_t` | Number of tensor channels. † |

**LMX result type:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t shape ( size_t h , size_t w , size_t c )
```

properties

**Native result:** `nnom_3d_shape_t`.

**Call shape [`shape`](../ml.lm2#L7284):**

```lm2
ml\nnom\shape(input_h input_w input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-28)

Source: [nnom_layers.h:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L27) · [nnom_layers.h:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_dc6db9b05e593795"></a>
## `shape_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@nnom_3d_shape_t` | Three-dimensional tensor shape. † |

**LMX result type:** `size_t`.

```c
size_t shape_size ( nnom_3d_shape_t * s )
```

nnom_qformat_t qformat(int8_t m, int8_t n);

**Native result:** `size_t`.

**Call shape [`shape_size`](../ml.lm2#L6743):**

```lm2
ml\nnom\shape_size(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-21)

Source: [nnom_layers.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L33) · [nnom_layers.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7fcc9a41c9868f98"></a>
## `simple_cell_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t simple_cell_build ( nnom_rnn_cell_t * cell )
```

the state buffer and computational buffer shape of the cell

**Native result:** `nnom_status_t`.

**Call shape [`simple_cell_build`](../ml.lm2#L7174):**

```lm2
ml\nnom\simple_cell_build(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_simple_cell.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-63)

Source: [nnom_simple_cell.c:62](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L62) · [nnom_simple_cell.h:78](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L78)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b71ac992b3b2e8f9"></a>
## `simple_cell_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t simple_cell_free ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`simple_cell_free`](../ml.lm2#L7179):**

```lm2
ml\nnom\simple_cell_free(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_simple_cell.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-57)

Source: [nnom_simple_cell.h:77](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L77)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_dc6075cbe9470eea"></a>
## `simple_cell_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t simple_cell_run ( nnom_rnn_cell_t * cell )
```

def call(self, inputs, states, training=None): prev_output = states[0] if nest.is_sequence(states) else states

h = K.dot(inputs, self.kernel)
h = K.bias_add(h, self.bias)

h2 = K.dot(prev_output, self.recurrent_kernel)
output = h + H2
output = self.activation(output)

new_state = [output] if nest.is_sequence(states) else output
return output, new_state

**Native result:** `nnom_status_t`.

**Call shape [`simple_cell_run`](../ml.lm2#L7185):**

```lm2
ml\nnom\simple_cell_run(input_cell)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_simple_cell.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-115)

Source: [nnom_simple_cell.c:100](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L100) · [nnom_simple_cell.h:79](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L79)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a159e879889e6ce9"></a>
## `simple_cell_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_simple_cell_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * simple_cell_s ( const nnom_simple_cell_config_t * config )
```

RNN cells The shape for RNN input is (batch, timestamp, feature), where batch is always 1.

SimpleCell

Simple RNN
unit = output shape
type of activation

**Native result:** `nnom_rnn_cell_t *`.

**Call shape [`simple_cell_s`](../ml.lm2#L6699):**

```lm2
ml\nnom\simple_cell_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_simple_cell.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-30)

Source: [nnom_simple_cell.c:27](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_simple_cell.c#L27) · [nnom_simple_cell.h:71](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L71) · [nnom_simple_cell.h:75](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_simple_cell.h#L75)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8769ba6aa8761aae"></a>
## `softmax_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t softmax_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`softmax_build`](../ml.lm2#L6998):**

```lm2
ml\nnom\softmax_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_softmax.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-64)

Source: [nnom_softmax.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a726d091757f257c"></a>
## `softmax_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t softmax_run ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`softmax_run`](../ml.lm2#L7004):**

```lm2
ml\nnom\softmax_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_softmax.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-76)

Source: [nnom_softmax.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L35) · [nnom_softmax.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_894971cd637f7729"></a>
## `softmax_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_softmax_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * softmax_s ( const nnom_softmax_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`softmax_s`](../ml.lm2#L6710):**

```lm2
ml\nnom\softmax_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_softmax.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-27)

Source: [nnom_softmax.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L39) · [nnom_softmax.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_softmax.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6eac59a1f4032499"></a>
## `stride`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `size_t` | Vertical component of the window step. † |
| `w` | `size_t` | Horizontal component of the window step. † |

**LMX result type:** `nnom_3d_shape_t`.

```c
nnom_3d_shape_t stride ( size_t h , size_t w )
```

**Native result:** `nnom_3d_shape_t`.

**Call shape [`stride`](../ml.lm2#L7270):**

```lm2
ml\nnom\stride(input_h input_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_layers.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-40)

Source: [nnom_layers.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_layers.h#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_554a1cd4c69ddf83"></a>
## `sub_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sub_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`sub_run`](../ml.lm2#L7009):**

```lm2
ml\nnom\sub_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-177)

Source: [nnom_matrix.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a134d4333d7a7cac"></a>
## `sub_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_matrix_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * sub_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`sub_s`](../ml.lm2#L6654):**

```lm2
ml\nnom\sub_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_matrix.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-38)

Source: [nnom_matrix.h:53](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_matrix.h#L53)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d48fceb1a8b718ef"></a>
## `sumpool_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sumpool_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`sumpool_build`](../ml.lm2#L7015):**

```lm2
ml\nnom\sumpool_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_sumpool.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-60)

Source: [nnom_sumpool.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L34) · [nnom_sumpool.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_fdc32026d48dbc88"></a>
## `sumpool_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sumpool_run ( nnom_layer_t * layer )
```

sum pooling, dynamic change Q format, must be used in the last layer before softmax in current version

**Native result:** `nnom_status_t`.

**Call shape [`sumpool_run`](../ml.lm2#L7021):**

```lm2
ml\nnom\sumpool_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_sumpool.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-73)

Source: [nnom_sumpool.c:72](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_sumpool.c#L72) · [nnom_sumpool.h:36](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9ef586fe6bf43d25"></a>
## `sumpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * sumpool_s ( const nnom_pool_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`sumpool_s`](../ml.lm2#L6677):**

```lm2
ml\nnom\sumpool_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_sumpool.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-22)

Source: [nnom_sumpool.h:38](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L38) · [nnom_sumpool.h:39](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_sumpool.h#L39)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab0516d24f265c71"></a>
## `tensor_chw2hwc_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `des` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `src` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

```c
void tensor_chw2hwc_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

change format from CHW to HWC the shape of the data, input data, output data

only support 3d tensor
change format from CHW to HWC

**Native result:** `void`.

**Call shape [`tensor_chw2hwc_q7`](../ml.lm2#L7211):**

```lm2
ml\nnom\tensor_chw2hwc_q7(input_des input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-183)

Source: [nnom_tensor.c:181](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L181) · [nnom_tensor.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L42) · [nnom_tensor.h:44](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L44)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b0639746a6f726cf"></a>
## `tensor_cpy_attr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `des` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `src` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_cpy_attr ( nnom_tensor_t * des , nnom_tensor_t * src )
```

this method copy the attributes of a tensor to a new tensor before that, src and des tensor must already have QTYPE and NUM_OF_DIM set. Note, the tensors must have the same lenght. this method wont cpy the memory pointer data (we will assign memory later after building)

**Native result:** `nnom_tensor_t *`.

**Call shape [`tensor_cpy_attr`](../ml.lm2#L7200):**

```lm2
ml\nnom\tensor_cpy_attr(input_des input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-137)

Source: [nnom_tensor.c:134](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L134) · [nnom_tensor.h:32](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_fb33e38e53a95107"></a>
## `tensor_get_num_channel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `size_t`.

```c
size_t tensor_get_num_channel ( nnom_tensor_t * t )
```

**Native result:** `size_t`.

**Call shape [`tensor_get_num_channel`](../ml.lm2#L7227):**

```lm2
ml\nnom\tensor_get_num_channel(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-39)

Source: [nnom_tensor.h:33](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L33)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3c3cc09a99052b75"></a>
## `tensor_hwc2chw_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `des` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `src` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

```c
void tensor_hwc2chw_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

only support 3d tensor change format from CHW to HWC the shape of the data, input data, output data

change format from CHW to HWC
the shape of the data, input data, output data

**Native result:** `void`.

**Call shape [`tensor_hwc2chw_q7`](../ml.lm2#L7218):**

```lm2
ml\nnom\tensor_hwc2chw_q7(input_des input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-162)

Source: [nnom_tensor.c:160](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L160) · [nnom_tensor.h:37](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L37) · [nnom_tensor.h:40](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4038f098f9a3f9d1"></a>
## `tensor_set_attr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `dec_bit` | `@nnom_qformat_param_t` | Per-tensor or per-axis fractional-bit counts defining quantization scales. † |
| `offset` | `@nnom_qformat_param_t` | Per-tensor or per-axis zero-point offsets for quantized values. † |
| `dim` | `@nnom_shape_data_t` | Array of dimension lengths copied into the tensor shape. † |
| `num_dim` | `uint32_t` | Number of entries in `dim`. † |
| `bitwidth` | `uint8_t` | Storage bit width of each quantized tensor element. † |

**LMX result type:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_set_attr ( nnom_tensor_t * t , nnom_qformat_param_t * dec_bit , nnom_qformat_param_t * offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )
```

set tensor by pointer for tensor with quantized type NNOM_QTYPE_PER_AXIS

**Native result:** `nnom_tensor_t *`.

**Call shape [`tensor_set_attr`](../ml.lm2#L5761):**

```lm2
ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-111)

Source: [nnom_tensor.c:109](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L109) · [nnom_tensor.h:30](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L30)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_de13283095be87dd"></a>
## `tensor_set_attr_v`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `dec_bit` | `nnom_qformat_param_t` | Shared fractional-bit count for per-tensor quantization. † |
| `offset` | `nnom_qformat_param_t` | Shared zero-point offset for per-tensor quantization. † |
| `dim` | `@nnom_shape_data_t` | Array of dimension lengths copied into the tensor shape. † |
| `num_dim` | `uint32_t` | Number of entries in `dim`. † |
| `bitwidth` | `uint8_t` | Storage bit width of each quantized tensor element. † |

**LMX result type:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_set_attr_v ( nnom_tensor_t * t , nnom_qformat_param_t dec_bit , nnom_qformat_param_t offset , nnom_shape_data_t * dim , uint32_t num_dim , uint8_t bitwidth )
```

set tensor by value for tensor with quantized type NNOM_QTYPE_PER_TENSOR

**Native result:** `nnom_tensor_t *`.

**Call shape [`tensor_set_attr_v`](../ml.lm2#L5740):**

```lm2
ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-93)

Source: [nnom_tensor.c:91](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L91) · [nnom_tensor.h:26](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L26) · [nnom_tensor.h:28](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L28)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5cf3220627d37216"></a>
## `tensor_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `size_t`.

```c
size_t tensor_size ( nnom_tensor_t * t )
```

tensor size

**Native result:** `size_t`.

**Call shape [`tensor_size`](../ml.lm2#L7233):**

```lm2
ml\nnom\tensor_size(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-22)

Source: [nnom_tensor.c:21](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/core/nnom_tensor.c#L21) · [nnom_tensor.h:34](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L34)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_79ed823b5f4e47dd"></a>
## `tensor_size_byte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `size_t`.

```c
size_t tensor_size_byte ( nnom_tensor_t * t )
```

**Native result:** `size_t`.

**Call shape [`tensor_size_byte`](../ml.lm2#L7238):**

```lm2
ml\nnom\tensor_size_byte(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_tensor.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-33)

Source: [nnom_tensor.h:35](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/nnom_tensor.h#L35)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_1046bf3cd132517e"></a>
## `upsample_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t upsample_build ( nnom_layer_t * layer )
```

Methods

**Native result:** `nnom_status_t`.

**Call shape [`upsample_build`](../ml.lm2#L7027):**

```lm2
ml\nnom\upsample_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_upsample.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-64)

Source: [nnom_upsample.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L46) · [nnom_upsample.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_43c8894fda28ba9b"></a>
## `upsample_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t upsample_run ( nnom_layer_t * layer )
```

up sampling, or so called unpooling

**Native result:** `nnom_status_t`.

**Call shape [`upsample_run`](../ml.lm2#L7033):**

```lm2
ml\nnom\upsample_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_upsample.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-88)

Source: [nnom_upsample.c:87](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/src/layers/nnom_upsample.c#L87) · [nnom_upsample.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_c07555b84e2f3e15"></a>
## `upsample_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_upsample_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * upsample_s ( const nnom_upsample_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`upsample_s`](../ml.lm2#L6721):**

```lm2
ml\nnom\upsample_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_upsample.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-22)

Source: [nnom_upsample.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L42) · [nnom_upsample.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_upsample.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d461d5fe332ab85e"></a>
## `zero_padding_build`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t zero_padding_build ( nnom_layer_t * layer )
```

method

**Native result:** `nnom_status_t`.

**Call shape [`zero_padding_build`](../ml.lm2#L7039):**

```lm2
ml\nnom\zero_padding_build(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_zero_padding.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-64)

Source: [nnom_zero_padding.h:46](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L46) · [nnom_zero_padding.h:47](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L47)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_aef3c1c3d0d1164b"></a>
## `zero_padding_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t zero_padding_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`zero_padding_run`](../ml.lm2#L7044):**

```lm2
ml\nnom\zero_padding_run(input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_zero_padding.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-87)

Source: [nnom_zero_padding.h:48](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7f33310a0587c26f"></a>
## `zeropadding_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `@const_nnom_zero_padding_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * zeropadding_s ( const nnom_zero_padding_config_t * config )
```

API

**Native result:** `nnom_layer_t *`.

**Call shape [`zeropadding_s`](../ml.lm2#L6732):**

```lm2
ml\nnom\zeropadding_s(input_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [nnom_zero_padding.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-22)

Source: [nnom_zero_padding.h:42](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L42) · [nnom_zero_padding.h:43](https://github.com/majianjia/nnom/blob/4d1d8fc05999e239ca2f3c482fc028362a52e3af/inc/layers/nnom_zero_padding.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)
