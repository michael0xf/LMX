# nnom:nnom — method reference

Pinned source version: `0.4.3 API, pinned post-release snapshot 2024-04-08`. License: Apache-2.0.

<a id="example"></a>
## LMX example · `shape_size`

A tensor has height 2, width 3 and four channels. How many values do all its pixels require?

```lm2
ImageElements:
    @ml\nnom\nnom_3d_shape_t: shape
    return: size_t
    run:
        return: ml\nnom\shape_size(shape)
```

The product 2 × 3 × 4 gives 24 elements. Byte capacity also depends on the size of each value.

[`shape_size`](#method-capi_dc6db9b05e593795)

## Practical examples

- [A quantized dense layer and ReLU](#scenario-more_science_quantized_dense_relu)

## Function examples

[`Concat`](#worked-capi_cd38bc96115c1273) · [`act_get_dec_bit`](#worked-capi_3a6ee1d1e020d8f3) · [`activation_free`](#worked-capi_b56458dbcd3aa42c) · [`add_s`](#worked-capi_198fe1634901afc1)

[`check_model_version`](#worked-capi_b59815fbe3f89038) · [`conv2d_free`](#worked-capi_ca165b49f3865489) · [`conv2d_s`](#worked-capi_0d261bbe71c3ffac) · [`conv_output_length`](#worked-capi_032f6e5c78f77aff)

[`dense_free`](#worked-capi_20b4e6c59593f34b) · [`gru_cell_s`](#worked-capi_2b8e9b65e34516af) · [`local_up_sampling_q7_HWC`](#worked-capi_681bd15372495969) · [`nnom_io_length`](#worked-capi_7a49946b58b65c95)

[`shape`](#worked-capi_273b1942fcbf1f15) · [`softmax_s`](#worked-capi_894971cd637f7729) · [`stride`](#worked-capi_6eac59a1f4032499) · [`tensor_size`](#worked-capi_5cf3220627d37216)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_57e713cb0d2363b0"></a>
## `Activation`

Activation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `act` | `@nnom_activation_t` | Activation object containing its run function, tensor reference, and activation kind. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Activation ( nnom_activation_t * act )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Activation`](../ml.lm2#L6749):**

```lm2
ml\nnom\Activation(input_act)
```

**C implementation:** [nnom_activation.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-30)

Source: [nnom_layers.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-90) · [LMX adapter: ml.lm2:6742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6742) · [nnom_activation.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-73) · [LMX adapter: ml.lm2:6742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6742)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:73 (nnom: Activation)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-73) · [LMX adapter: ml.lm2:6742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6742)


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

**Call shape [`Add`](../ml.lm2#L4056):**

```lm2
ml\nnom\Add(input_oshift)
```

**C implementation:** [nnom_matrix.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-54)

Source: [nnom_matrix.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-55) · [LMX adapter: ml.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4051)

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

**Call shape [`AdvReLU`](../ml.lm2#L4015):**

```lm2
ml\nnom\AdvReLU(input_alpha input_max input_threshold)
```

**C implementation:** [nnom_activation.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-87)

Source: [nnom_activation.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-76) · [LMX adapter: ml.lm2:4006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4006)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:76 (nnom: AdvReLU)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-76) · [LMX adapter: ml.lm2:4006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4006)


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

**Call shape [`AvgPool`](../ml.lm2#L4250):**

```lm2
ml\nnom\AvgPool(input_k input_s input_pad_type)
```

**C implementation:** [nnom_avgpool.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-52)

Source: [nnom_avgpool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-40) · [LMX adapter: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4241)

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

**Call shape [`BaseLayer`](../ml.lm2#L6406):**

```lm2
ml\nnom\BaseLayer()
```

**C implementation:** [nnom_baselayer.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-32)

Source: [nnom_baselayer.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-37) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_cd38bc96115c1273"></a>
## `Concat`

concate method concate requires more than one input module. aux input will be allocated in model.merge()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `axis` | `int8_t` | Tensor dimension along which input tensors are concatenated. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Concat ( int8_t axis )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Concat`](../ml.lm2#L4116):**

```lm2
ml\nnom\Concat(input_axis)
```

<a id="worked-capi_cd38bc96115c1273"></a>
**LMX example · `Concat`**

Save the address returned by `Concat` and check it before accessing the data.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\Concat(axis)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [nnom_concat.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-32)

Source: [nnom_concat.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-30) · [nnom_concat.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-48) · [LMX adapter: ml.lm2:4110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4110)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d1bac98886729aeb"></a>
## `Conv2D`

-- NN Constructers -- conv2d

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filters` | `uint32_t` | Number of convolution output filters/channels. † |
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `d` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |
| `w` | `const: @nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `const: @nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Conv2D ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Conv2D`](../ml.lm2#L5927):**

```lm2
ml\nnom\Conv2D(input_filters input_k input_s input_d input_pad_type input_w input_b)
```

<details>
<summary>Details from the library documentation</summary>

Conv2D
multiplier of (output/input channel),
shape of kernal, shape of strides, weight struct, bias struct

</details>

**C implementation:** [nnom_conv2d.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-108)

Source: [nnom_conv2d.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-105) · [nnom_layers.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-105) · [LMX adapter: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5909) · [nnom_conv2d.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-76) · [LMX adapter: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5909)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d017fa14440f2d0e"></a>
## `Conv2DTrans`

deconv2d

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filters` | `uint32_t` | Number of convolution output filters/channels. † |
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `d` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |
| `w` | `const: @nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `const: @nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Conv2DTrans ( uint32_t filters , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Conv2DTrans`](../ml.lm2#L5939):**

```lm2
ml\nnom\Conv2DTrans(input_filters input_k input_s input_d input_pad_type input_w input_b)
```

**C implementation:** [nnom_conv2d_trans.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-36)

Source: [nnom_layers.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-110) · [LMX adapter: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5909) · [nnom_conv2d_trans.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-45) · [LMX adapter: ml.lm2:5909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5909)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_774afaf17e7441c2"></a>
## `Cropping`

Cropping layer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pad` | `nnom_border_t` | Top, bottom, left, and right extents removed from the input. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Cropping ( nnom_border_t pad )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Cropping`](../ml.lm2#L6072):**

```lm2
ml\nnom\Cropping(input_pad)
```

**C implementation:** [nnom_cropping.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-31)

Source: [nnom_cropping.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-30) · [nnom_cropping.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-42) · [LMX adapter: ml.lm2:6066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6066)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_84f445aaa4dd0370"></a>
## `DW_Conv2D`

depthwise_convolution

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multiplier` | `uint32_t` | Number of depthwise output filters per input channel. † |
| `k` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `s` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `d` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `pad_type` | `nnom_padding_t` | Padding policy such as SAME or VALID for spatial output dimensions. † |
| `w` | `const: @nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `const: @nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * DW_Conv2D ( uint32_t multiplier , nnom_3d_shape_t k , nnom_3d_shape_t s , nnom_3d_shape_t d , nnom_padding_t pad_type , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`DW_Conv2D`](../ml.lm2#L5961):**

```lm2
ml\nnom\DW_Conv2D(input_multiplier input_k input_s input_d input_pad_type input_w input_b)
```

**C implementation:** [nnom_dw_conv2d.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-40)

Source: [nnom_layers.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-114) · [LMX adapter: ml.lm2:5943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5943) · [nnom_dw_conv2d.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-37) · [LMX adapter: ml.lm2:5943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5943)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b5a683238367e985"></a>
## `Dense`

fully connected, dense

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_unit` | `size_t` | Number of output units of the fully connected layer. † |
| `w` | `const: @nnom_weight_t` | Quantized weight descriptor containing the weight-data pointer and scaling shift. † |
| `b` | `const: @nnom_bias_t` | Quantized bias descriptor containing the bias-data pointer and scaling shift. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Dense ( size_t output_unit , const nnom_weight_t * w , const nnom_bias_t * b )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Dense`](../ml.lm2#L5891):**

```lm2
ml\nnom\Dense(input_output_unit input_w input_b)
```

**C implementation:** [nnom_dense.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-72)

Source: [nnom_layers.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-118) · [LMX adapter: ml.lm2:5881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5881) · [nnom_dense.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-57) · [LMX adapter: ml.lm2:5881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5881)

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

**Call shape [`Flatten`](../ml.lm2#L6411):**

```lm2
ml\nnom\Flatten()
```

**C implementation:** [nnom_flatten.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-30)

Source: [nnom_flatten.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-40) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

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

**Call shape [`GlobalAvgPool`](../ml.lm2#L6416):**

```lm2
ml\nnom\GlobalAvgPool()
```

**C implementation:** [nnom_global_pool.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-72)

Source: [nnom_global_pool.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-46) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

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

**Call shape [`GlobalMaxPool`](../ml.lm2#L6421):**

```lm2
ml\nnom\GlobalMaxPool()
```

**C implementation:** [nnom_global_pool.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-56)

Source: [nnom_global_pool.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-45) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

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

**Call shape [`GlobalSumPool`](../ml.lm2#L6426):**

```lm2
ml\nnom\GlobalSumPool()
```

**C implementation:** [nnom_global_pool.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-89)

Source: [nnom_global_pool.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-47) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b3305d4318f040dc"></a>
## `Input`

Layer APIs ****** (a summary for each individual layer's files)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_buf` | `@` | Application buffer supplying the model's input tensor values. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Input ( nnom_3d_shape_t input_shape , void * p_buf )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Input`](../ml.lm2#L4278):**

```lm2
ml\nnom\Input(input_input_shape input_p_buf)
```

<details>
<summary>Details from the library documentation</summary>

input/output

</details>

**C implementation:** [nnom_input.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-73)

Source: [nnom_layers.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-70) · [LMX adapter: ml.lm2:4270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4270) · [nnom_input.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-50) · [LMX adapter: ml.lm2:4270](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4270)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_777da4b86c1089c7"></a>
## `Lambda`

Lambda Layers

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

**Native result:** `nnom_layer_t *`.

**Call shape [`Lambda`](../ml.lm2#L4134):**

```lm2
ml\nnom\Lambda(input_run input_build input_free input_parameters)
```

<details>
<summary>Details from the library documentation</summary>

TODO: extended to multiple IO layer

</details>

**C implementation:** [nnom_lambda.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=en#line-35)

Source: [nnom_lambda.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lambda.c&lang=en#line-34) · [nnom_layers.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-122) · [LMX adapter: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4121) · [nnom_layers.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-123) · [LMX adapter: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4121) · [nnom_layers.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-124) · [LMX adapter: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4121) · [nnom_layers.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-125) · [LMX adapter: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4121) · [nnom_layers.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-123) · [LMX adapter: ml.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4121)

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

**Call shape [`LeakyReLU`](../ml.lm2#L4033):**

```lm2
ml\nnom\LeakyReLU(input_alpha)
```

**C implementation:** [nnom_activation.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-76)

Source: [nnom_activation.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-75) · [LMX adapter: ml.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4028)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:75 (nnom: LeakyReLU)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-75) · [LMX adapter: ml.lm2:4028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4028)


<a id="method-capi_e883d751f3e36176"></a>
## `MaxPool`

Pooling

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

**Native result:** `nnom_layer_t *`.

**Call shape [`MaxPool`](../ml.lm2#L4258):**

```lm2
ml\nnom\MaxPool(input_k input_s input_pad_type)
```

**C implementation:** [nnom_maxpool.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-50)

Source: [nnom_layers.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-77) · [LMX adapter: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4241) · [nnom_maxpool.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-57) · [LMX adapter: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4241)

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

**Call shape [`Mult`](../ml.lm2#L4061):**

```lm2
ml\nnom\Mult(input_oshift)
```

**C implementation:** [nnom_matrix.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-78)

Source: [nnom_matrix.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-57) · [LMX adapter: ml.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4051)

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

**Call shape [`Output`](../ml.lm2#L4289):**

```lm2
ml\nnom\Output(input_output_shape input_p_buf)
```

**C implementation:** [nnom_output.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-37)

Source: [nnom_output.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-37) · [LMX adapter: ml.lm2:4282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4282)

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

**Call shape [`ReLU`](../ml.lm2#L6431):**

```lm2
ml\nnom\ReLU()
```

**C implementation:** [nnom_activation.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-65)

Source: [nnom_activation.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-74) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:74 (nnom: ReLU)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-74) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)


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

**Call shape [`Sigmoid`](../ml.lm2#L4100):**

```lm2
ml\nnom\Sigmoid(input_dec_bit)
```

**C implementation:** [nnom_activation.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-98)

Source: [nnom_activation.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-77) · [LMX adapter: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4095)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:77 (nnom: Sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-77) · [LMX adapter: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4095)


<a id="method-capi_46c5bc5403c19c25"></a>
## `Softmax`

### Arguments

No arguments.

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * Softmax ( void )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`Softmax`](../ml.lm2#L6436):**

```lm2
ml\nnom\Softmax()
```

**C implementation:** [nnom_softmax.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-35)

Source: [nnom_softmax.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-41) · [LMX adapter: ml.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6401)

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

**Call shape [`Sub`](../ml.lm2#L4066):**

```lm2
ml\nnom\Sub(input_oshift)
```

**C implementation:** [nnom_matrix.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-66)

Source: [nnom_matrix.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-56) · [LMX adapter: ml.lm2:4051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4051)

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

**Call shape [`SumPool`](../ml.lm2#L4265):**

```lm2
ml\nnom\SumPool(input_k input_s input_pad_type)
```

**C implementation:** [nnom_sumpool.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-46)

Source: [nnom_sumpool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-40) · [LMX adapter: ml.lm2:4241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4241)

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

**Call shape [`TanH`](../ml.lm2#L4105):**

```lm2
ml\nnom\TanH(input_dec_bit)
```

**C implementation:** [nnom_activation.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-109)

Source: [nnom_activation.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-78) · [LMX adapter: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4095)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:78 (nnom: TanH)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-78) · [LMX adapter: ml.lm2:4095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4095)


<a id="method-capi_26eaaf041b5be505"></a>
## `UpSample`

padding, cropping, upsample

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kernel` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * UpSample ( nnom_3d_shape_t kernel )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`UpSample`](../ml.lm2#L6021):**

```lm2
ml\nnom\UpSample(input_kernel)
```

<details>
<summary>Details from the library documentation</summary>

up sampling layer

</details>

**C implementation:** [nnom_upsample.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-31)

Source: [nnom_upsample.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-30) · [nnom_layers.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-85) · [LMX adapter: ml.lm2:6015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6015) · [nnom_upsample.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-44) · [LMX adapter: ml.lm2:6015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6015)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_40274caf359f8e2e"></a>
## `ZeroPadding`

Zero padding layer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pad` | `nnom_border_t` | Top, bottom, left, and right extents filled with zeros. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * ZeroPadding ( nnom_border_t pad )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`ZeroPadding`](../ml.lm2#L6078):**

```lm2
ml\nnom\ZeroPadding(input_pad)
```

**C implementation:** [nnom_zero_padding.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-31)

Source: [nnom_zero_padding.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-30) · [nnom_zero_padding.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-44) · [LMX adapter: ml.lm2:6066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6066)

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

**Call shape [`act_adv_relu`](../ml.lm2#L4046):**

```lm2
ml\nnom\act_adv_relu(input_negative_slope input_max input_threshold)
```

**C implementation:** [nnom_activation.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-301)

Source: [nnom_activation.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-83) · [LMX adapter: ml.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4037)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:83 (nnom: act_adv_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-83) · [LMX adapter: ml.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4037)


<a id="method-capi_3df1ce437298ca0d"></a>
## `act_delete`

activation delete

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `act` | `@nnom_activation_t` | Activation object containing its run function, tensor reference, and activation kind. † |

```c
void act_delete ( nnom_activation_t * act )
```

**Native result:** `void`.

**Call shape [`act_delete`](../ml.lm2#L6759):**

```lm2
ml\nnom\act_delete(input_act)
```

**C implementation:** [nnom_activation.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-119)

Source: [nnom_activation.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-65) · [LMX adapter: ml.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6753) · [nnom_activation.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-66) · [LMX adapter: ml.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6753)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:66 (nnom: act_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-66) · [LMX adapter: ml.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6753)


<a id="method-capi_3a6ee1d1e020d8f3"></a>
## `act_get_dec_bit`

utils

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `nnom_activation_type_t` | Activation kind used to determine its output quantization format. † |
| `dec_bit` | `int32_t` | Number of fractional bits in the quantized activation input format. † |

**LMX result type:** `int32_t`.

```c
int32_t act_get_dec_bit ( nnom_activation_type_t type , int32_t dec_bit )
```

**Native result:** `int32_t`.

**Call shape [`act_get_dec_bit`](../ml.lm2#L4324):**

```lm2
ml\nnom\act_get_dec_bit(input_type input_dec_bit)
```

<a id="worked-capi_3a6ee1d1e020d8f3"></a>
**LMX example · `act_get_dec_bit`**

Compare the result of `act_get_dec_bit` with a reference value `expected` of the same type.

```lm2
int32_t: observed := ml\nnom\act_get_dec_bit(givenType dec_bit)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

return the decimal bit if the activation will change the q format of the layer.

</details>

**C implementation:** [nnom_activation.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-364)

Source: [nnom_activation.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-363) · [nnom_activation.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-89) · [LMX adapter: ml.lm2:4316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4316) · [nnom_activation.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-90) · [LMX adapter: ml.lm2:4316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4316)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:90 (nnom: act_get_dec_bit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-90) · [LMX adapter: ml.lm2:4316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4316)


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

**Call shape [`act_hard_sigmoid`](../ml.lm2#L4076):**

```lm2
ml\nnom\act_hard_sigmoid(input_dec_bit)
```

**C implementation:** [nnom_activation.c:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-351)

Source: [nnom_activation.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-87) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:87 (nnom: act_hard_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-87) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)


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

**Call shape [`act_hard_tanh`](../ml.lm2#L4081):**

```lm2
ml\nnom\act_hard_tanh(input_dec_bit)
```

**C implementation:** [nnom_activation.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-339)

Source: [nnom_activation.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-86) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:86 (nnom: act_hard_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-86) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)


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

**Call shape [`act_leaky_relu`](../ml.lm2#L4024):**

```lm2
ml\nnom\act_leaky_relu(input_alpha)
```

**C implementation:** [nnom_activation.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-289)

Source: [nnom_activation.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-82) · [LMX adapter: ml.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4019)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:82 (nnom: act_leaky_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-82) · [LMX adapter: ml.lm2:4019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4019)


<a id="method-capi_50ec4b260ac8d5fc"></a>
## `act_relu`

Activation APIs Softmax is not considered as activation in NNoM, Softmax is in layer API.

### Arguments

No arguments.

**LMX result type:** `@nnom_activation_t`.

```c
nnom_activation_t * act_relu ( void )
```

**Native result:** `nnom_activation_t *`.

**Call shape [`act_relu`](../ml.lm2#L6398):**

```lm2
ml\nnom\act_relu()
```

**C implementation:** [nnom_activation.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-278)

Source: [nnom_layers.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-180) · [LMX adapter: ml.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6392) · [nnom_activation.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-81) · [LMX adapter: ml.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6392)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_activation.h:81 (nnom: act_relu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-81) · [LMX adapter: ml.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6392)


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

**Call shape [`act_sigmoid`](../ml.lm2#L4086):**

```lm2
ml\nnom\act_sigmoid(input_dec_bit)
```

**C implementation:** [nnom_activation.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-327)

Source: [nnom_activation.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-85) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:85 (nnom: act_sigmoid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-85) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)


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

**Call shape [`act_tanh`](../ml.lm2#L4091):**

```lm2
ml\nnom\act_tanh(input_dec_bit)
```

**C implementation:** [nnom_activation.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-315)

Source: [nnom_activation.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-84) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:84 (nnom: act_tanh)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-84) · [LMX adapter: ml.lm2:4071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4071)


<a id="method-capi_13f3e328c1d7bf1b"></a>
## `act_tensor_run`

a direct api on tensor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `act` | `@nnom_activation_t` | Activation object containing its run function, tensor reference, and activation kind. † |
| `tensor` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t act_tensor_run ( nnom_activation_t * act , nnom_tensor_t * tensor )
```

**Native result:** `nnom_status_t`.

**Call shape [`act_tensor_run`](../ml.lm2#L5395):**

```lm2
ml\nnom\act_tensor_run(input_act input_tensor)
```

<details>
<summary>Details from the library documentation</summary>

a direct api to run activate a tensor

</details>

**C implementation:** [nnom_activation.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-383)

Source: [nnom_activation.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-382) · [nnom_activation.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-68) · [LMX adapter: ml.lm2:5386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5386) · [nnom_activation.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-69) · [LMX adapter: ml.lm2:5386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5386)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:69 (nnom: act_tensor_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-69) · [LMX adapter: ml.lm2:5386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5386)


<a id="method-capi_b56458dbcd3aa42c"></a>
## `activation_free`

activation takes act instance which is created. therefore, it must be free when activation is deleted. this is the callback in layer->free

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t activation_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`activation_free`](../ml.lm2#L6804):**

```lm2
ml\nnom\activation_free(input_layer)
```

<a id="worked-capi_b56458dbcd3aa42c"></a>
**LMX example · `activation_free`**

Call `activation_free` once and compare the status with the one expected for this case.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\activation_free(layer)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [nnom_activation.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-125)

Source: [nnom_activation.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-123) · [nnom_activation.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-63) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:63 (nnom: activation_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-63) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)


<a id="method-capi_914f42324f2871c1"></a>
## `activation_run`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t activation_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`activation_run`](../ml.lm2#L6810):**

```lm2
ml\nnom\activation_run(input_layer)
```

**C implementation:** [nnom_activation.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_activation.c&lang=en#line-132)

Source: [nnom_activation.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-61) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_activation.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-62) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_activation.h:62 (nnom: activation_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_activation.h&lang=en#line-62) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)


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

**Call shape [`add_run`](../ml.lm2#L6815):**

```lm2
ml\nnom\add_run(input_layer)
```

**C implementation:** [nnom_matrix.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-145)

Source: [nnom_matrix.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-47) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_198fe1634901afc1"></a>
## `add_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_matrix_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * add_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`add_s`](../ml.lm2#L6633):**

```lm2
ml\nnom\add_s(input_config)
```

<a id="worked-capi_198fe1634901afc1"></a>
**LMX example · `add_s`**

Save the address returned by `add_s` and check it before accessing the data.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\add_s(config)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [nnom_matrix.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-30)

Source: [nnom_matrix.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-51) · [LMX adapter: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6627) · [nnom_matrix.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-52) · [LMX adapter: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6627)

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

**Call shape [`avgpool_build`](../ml.lm2#L6820):**

```lm2
ml\nnom\avgpool_build(input_layer)
```

**C implementation:** [nnom_avgpool.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-65)

Source: [nnom_layers.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-143) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`avgpool_run`](../ml.lm2#L6825):**

```lm2
ml\nnom\avgpool_run(input_layer)
```

**C implementation:** [nnom_avgpool.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-82)

Source: [nnom_avgpool.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-36) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a7f1d37a6e29cf51"></a>
## `avgpool_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * avgpool_s ( const nnom_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`avgpool_s`](../ml.lm2#L6654):**

```lm2
ml\nnom\avgpool_s(input_config)
```

**C implementation:** [nnom_avgpool.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_avgpool.c&lang=en#line-27)

Source: [nnom_avgpool.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-38) · [LMX adapter: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6648) · [nnom_avgpool.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-39) · [LMX adapter: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6648)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_700b76a322c16251"></a>
## `avgpooling_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t avgpooling_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call form `avgpooling_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [nnom_avgpool.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-34) · [LMX description: nnom_nnom.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-118) · [nnom_avgpool.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_avgpool.h&lang=en#line-35) · [LMX description: nnom_nnom.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_85e99524301a214e"></a>
## `baselayer_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_layer_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * baselayer_s ( const nnom_layer_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`baselayer_s`](../ml.lm2#L6610):**

```lm2
ml\nnom\baselayer_s(input_config)
```

<details>
<summary>Details from the library documentation</summary>

this layer copys the input to the output

</details>

**C implementation:** [nnom_baselayer.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-24)

Source: [nnom_baselayer.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-22) · [nnom_baselayer.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-35) · [LMX adapter: ml.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6604) · [nnom_baselayer.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-36) · [LMX adapter: ml.lm2:6604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6604)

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

**Call shape [`border`](../ml.lm2#L7315):**

```lm2
ml\nnom\border(input_top input_bottom input_left input_right)
```

**C implementation:** [nnom_layers.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-49)

Source: [nnom_layers.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-32) · [LMX adapter: ml.lm2:7304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7304)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b59815fbe3f89038"></a>
## `check_model_version`

check version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model_version` | `ulong` | Version encoded by the generated model, checked against the runtime. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t check_model_version ( unsigned long model_version )
```

**Native result:** `nnom_status_t`.

**Call shape [`check_model_version`](../ml.lm2#L7326):**

```lm2
ml\nnom\check_model_version(input_model_version)
```

<a id="worked-capi_b59815fbe3f89038"></a>
**LMX example · `check_model_version`**

Call `check_model_version` once and compare the status with the one expected for this case.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\check_model_version(model_version)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [nnom.c:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1091)

Source: [nnom.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-401) · [LMX adapter: ml.lm2:7320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7320) · [nnom.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-402) · [LMX adapter: ml.lm2:7320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7320)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:402 (nnom: check_model_version)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-402) · [LMX adapter: ml.lm2:7320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7320)


<a id="method-capi_53abb74e81bf1a55"></a>
## `chw2hwc_q7`

(deprecated) change format from CHW to HWC the shape of the data, input data, output data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_in` | `@q7_t` | Quantized input tensor in channel-height-width order. † |
| `p_out` | `@q7_t` | Destination tensor in height-width-channel order. † |

```c
void chw2hwc_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

**Native result:** `void`.

**Call shape [`chw2hwc_q7`](../ml.lm2#L4303):**

```lm2
ml\nnom\chw2hwc_q7(input_shape input_p_in input_p_out)
```

**C implementation:** [nnom_tensor.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-228)

Source: [nnom_tensor.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-225) · [nnom_tensor.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-48) · [LMX adapter: ml.lm2:4294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4e8eafbeb45ef2ef"></a>
## `concat_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t concat_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`concat_build`](../ml.lm2#L6831):**

```lm2
ml\nnom\concat_build(input_layer)
```

**C implementation:** [nnom_concat.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-66)

Source: [nnom_concat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-42) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_concat.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-43) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`concat_run`](../ml.lm2#L6836):**

```lm2
ml\nnom\concat_run(input_layer)
```

**C implementation:** [nnom_concat.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-149)

Source: [nnom_concat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-44) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ad8643fc0145c62b"></a>
## `concat_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_concat_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * concat_s ( const nnom_concat_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`concat_s`](../ml.lm2#L6485):**

```lm2
ml\nnom\concat_s(input_config)
```

**C implementation:** [nnom_concat.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_concat.c&lang=en#line-22)

Source: [nnom_concat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-46) · [LMX adapter: ml.lm2:6479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6479) · [nnom_concat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_concat.h&lang=en#line-47) · [LMX adapter: ml.lm2:6479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6479)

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

**Call shape [`conv2d_build`](../ml.lm2#L6841):**

```lm2
ml\nnom\conv2d_build(input_layer)
```

**C implementation:** [nnom_conv2d.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-196)

Source: [nnom_conv2d.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-68) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`conv2d_free`](../ml.lm2#L6846):**

```lm2
ml\nnom\conv2d_free(input_layer)
```

<a id="worked-capi_ca165b49f3865489"></a>
**LMX example · `conv2d_free`**

Call `conv2d_free` once and compare the status with the one expected for this case.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\conv2d_free(layer)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [nnom_conv2d.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-237)

Source: [nnom_conv2d.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-69) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a93424a245a88ca6"></a>
## `conv2d_run`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_run`](../ml.lm2#L6852):**

```lm2
ml\nnom\conv2d_run(input_layer)
```

**C implementation:** [nnom_conv2d.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-250)

Source: [nnom_conv2d.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-66) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_conv2d.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-67) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0d261bbe71c3ffac"></a>
## `conv2d_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_conv2d_config_t` | Convolution configuration containing quantization kind, weight/bias tensors, shifts, channels, kernel, stride, padding, and dilation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * conv2d_s ( const nnom_conv2d_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`conv2d_s`](../ml.lm2#L6497):**

```lm2
ml\nnom\conv2d_s(input_config)
```

<a id="worked-capi_0d261bbe71c3ffac"></a>
**LMX example · `conv2d_s`**

Save the address returned by `conv2d_s` and check it before accessing the data.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\conv2d_s(config)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

a machine friendly api, with suffix _s for structured configuration.

</details>

**C implementation:** [nnom_conv2d.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-29)

Source: [nnom_conv2d.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-28) · [nnom_conv2d.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-74) · [LMX adapter: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6490) · [nnom_conv2d.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-75) · [LMX adapter: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6490)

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

**Call shape [`conv2d_trans_build`](../ml.lm2#L6857):**

```lm2
ml\nnom\conv2d_trans_build(input_layer)
```

**C implementation:** [nnom_conv2d_trans.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-60)

Source: [nnom_conv2d_trans.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-38) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5c9a262844cf3f2e"></a>
## `conv2d_trans_run`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t conv2d_trans_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`conv2d_trans_run`](../ml.lm2#L6863):**

```lm2
ml\nnom\conv2d_trans_run(input_layer)
```

**C implementation:** [nnom_conv2d_trans.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-108)

Source: [nnom_conv2d_trans.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-36) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_conv2d_trans.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-37) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9bd9e56452ec791a"></a>
## `conv2d_trans_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_conv2d_config_t` | Convolution configuration containing quantization kind, weight/bias tensors, shifts, channels, kernel, stride, padding, and dilation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * conv2d_trans_s ( const nnom_conv2d_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`conv2d_trans_s`](../ml.lm2#L6504):**

```lm2
ml\nnom\conv2d_trans_s(input_config)
```

**C implementation:** [nnom_conv2d_trans.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-23)

Source: [nnom_conv2d_trans.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-43) · [LMX adapter: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6490) · [nnom_conv2d_trans.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-44) · [LMX adapter: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6490)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_032f6e5c78f77aff"></a>
## `conv_output_length`

utils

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

**Native result:** `uint32_t`.

**Call shape [`conv_output_length`](../ml.lm2#L5980):**

```lm2
ml\nnom\conv_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
```

<a id="worked-capi_032f6e5c78f77aff"></a>
**LMX example · `conv_output_length`**

Compare the result of `conv_output_length` with a threshold of 16, including the boundary.

```lm2
uint32_t: measured := ml\nnom\conv_output_length(input_length filter_size padding stride dilation)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

keras's implementation.
source: https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L85

</details>

**C implementation:** [nnom_conv2d.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-183)

Source: [nnom_conv2d.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d.c&lang=en#line-181) · [nnom_conv2d.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-71) · [LMX adapter: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5966) · [nnom_conv2d.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d.h&lang=en#line-72) · [LMX adapter: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5966)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5effbaa04c5f3e97"></a>
## `conv_trans_output_length`

utils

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

**Native result:** `uint32_t`.

**Call shape [`conv_trans_output_length`](../ml.lm2#L5990):**

```lm2
ml\nnom\conv_trans_output_length(input_input_length input_filter_size input_padding input_stride input_dilation)
```

<details>
<summary>Details from the library documentation</summary>

utils, keras method
https://github.com/keras-team/keras/blob/7a39b6c62d43c25472b2c2476bd2a8983ae4f682/keras/utils/conv_utils.py#L114
https://github.com/tensorflow/tensorflow/blob/2b96f3662bd776e277f86997659e61046b56c315/tensorflow/python/layers/utils.py#L156

</details>

**C implementation:** [nnom_conv2d_trans.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-52)

Source: [nnom_conv2d_trans.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_conv2d_trans.c&lang=en#line-49) · [nnom_conv2d_trans.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-40) · [LMX adapter: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5966) · [nnom_conv2d_trans.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_conv2d_trans.h&lang=en#line-41) · [LMX adapter: ml.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5966)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_15131f2ec5ae3064"></a>
## `cropping_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t cropping_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`cropping_build`](../ml.lm2#L6869):**

```lm2
ml\nnom\cropping_build(input_layer)
```

**C implementation:** [nnom_cropping.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-45)

Source: [nnom_cropping.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-36) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_cropping.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-37) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`cropping_run`](../ml.lm2#L6874):**

```lm2
ml\nnom\cropping_run(input_layer)
```

**C implementation:** [nnom_cropping.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-69)

Source: [nnom_cropping.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-38) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab820ce61400cb08"></a>
## `cropping_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_cropping_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * cropping_s ( const nnom_cropping_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`cropping_s`](../ml.lm2#L6523):**

```lm2
ml\nnom\cropping_s(input_config)
```

**C implementation:** [nnom_cropping.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_cropping.c&lang=en#line-22)

Source: [nnom_cropping.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-40) · [LMX adapter: ml.lm2:6516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6516) · [nnom_cropping.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_cropping.h&lang=en#line-41) · [LMX adapter: ml.lm2:6516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6516)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ec892534d84d7f2d"></a>
## `default_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t default_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`default_build`](../ml.lm2#L6880):**

```lm2
ml\nnom\default_build(input_layer)
```

<details>
<summary>Details from the library documentation</summary>

this is call while output shape is not defined.
this will set the output shape same as input shape, and it set only the primary IO
this cannot be used as first layer, of course...

</details>

**C implementation:** [nnom_baselayer.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-64)

Source: [nnom_baselayer.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-61) · [nnom_baselayer.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-31) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_baselayer.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-32) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ed2c8d1a532ba749"></a>
## `default_run`

simply copy input to output

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t default_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`default_run`](../ml.lm2#L6886):**

```lm2
ml\nnom\default_run(input_layer)
```

**C implementation:** [nnom_baselayer.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-83)

Source: [nnom_baselayer.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_baselayer.c&lang=en#line-82) · [nnom_baselayer.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_baselayer.h&lang=en#line-33) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`delete_tensor`](../ml.lm2#L7247):**

```lm2
ml\nnom\delete_tensor(input_t)
```

**C implementation:** [nnom_tensor.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-85)

Source: [nnom_tensor.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-24) · [LMX adapter: ml.lm2:7243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7243)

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

**Call shape [`dense_build`](../ml.lm2#L6891):**

```lm2
ml\nnom\dense_build(input_layer)
```

**C implementation:** [nnom_dense.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-138)

Source: [nnom_dense.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-52) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_20b4e6c59593f34b"></a>
## `dense_free`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dense_free ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`dense_free`](../ml.lm2#L6897):**

```lm2
ml\nnom\dense_free(input_layer)
```

<a id="worked-capi_20b4e6c59593f34b"></a>
**LMX example · `dense_free`**

Call `dense_free` once and compare the status with the one expected for this case.

```lm2
ml\nnom\nnom_status_t: observed := ml\nnom\dense_free(layer)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [nnom_dense.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-177)

Source: [nnom_dense.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-50) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_dense.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-51) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`dense_run`](../ml.lm2#L6902):**

```lm2
ml\nnom\dense_run(input_layer)
```

**C implementation:** [nnom_dense.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-190)

Source: [nnom_dense.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-53) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_17718a848611767f"></a>
## `dense_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_dense_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * dense_s ( const nnom_dense_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`dense_s`](../ml.lm2#L6534):**

```lm2
ml\nnom\dense_s(input_config)
```

**C implementation:** [nnom_dense.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dense.c&lang=en#line-27)

Source: [nnom_dense.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-55) · [LMX adapter: ml.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6528) · [nnom_dense.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dense.h&lang=en#line-56) · [LMX adapter: ml.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6528)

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

**Call shape [`dilation`](../ml.lm2#L7259):**

```lm2
ml\nnom\dilation(input_h input_w)
```

**C implementation:** [nnom_layers.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-44)

Source: [nnom_layers.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-31) · [LMX adapter: ml.lm2:7252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7252)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6b140c4bff2eac4a"></a>
## `dw_conv2d_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t dw_conv2d_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`dw_conv2d_build`](../ml.lm2#L6908):**

```lm2
ml\nnom\dw_conv2d_build(input_layer)
```

**C implementation:** [nnom_dw_conv2d.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-53)

Source: [nnom_dw_conv2d.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-31) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_dw_conv2d.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-32) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`dw_conv2d_run`](../ml.lm2#L6913):**

```lm2
ml\nnom\dw_conv2d_run(input_layer)
```

**C implementation:** [nnom_dw_conv2d.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-95)

Source: [nnom_dw_conv2d.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-33) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_107c8e98a8918a2e"></a>
## `dw_conv2d_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_conv2d_config_t` | Convolution configuration containing quantization kind, weight/bias tensors, shifts, channels, kernel, stride, padding, and dilation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * dw_conv2d_s ( const nnom_conv2d_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`dw_conv2d_s`](../ml.lm2#L6511):**

```lm2
ml\nnom\dw_conv2d_s(input_config)
```

**C implementation:** [nnom_dw_conv2d.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_dw_conv2d.c&lang=en#line-27)

Source: [nnom_dw_conv2d.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-35) · [LMX adapter: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6490) · [nnom_dw_conv2d.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_dw_conv2d.h&lang=en#line-36) · [LMX adapter: ml.lm2:6490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6490)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ec8152a0fb950fe3"></a>
## `flatten_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t flatten_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`flatten_build`](../ml.lm2#L6919):**

```lm2
ml\nnom\flatten_build(input_layer)
```

**C implementation:** [nnom_flatten.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-63)

Source: [nnom_flatten.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-34) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_flatten.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-35) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`flatten_run`](../ml.lm2#L6924):**

```lm2
ml\nnom\flatten_run(input_layer)
```

**C implementation:** [nnom_flatten.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-77)

Source: [nnom_flatten.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-36) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_8fd626948dd258df"></a>
## `flatten_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_flatten_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * flatten_s ( const nnom_flatten_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`flatten_s`](../ml.lm2#L6546):**

```lm2
ml\nnom\flatten_s(input_config)
```

**C implementation:** [nnom_flatten.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_flatten.c&lang=en#line-22)

Source: [nnom_flatten.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-38) · [LMX adapter: ml.lm2:6539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6539) · [nnom_flatten.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_flatten.h&lang=en#line-39) · [LMX adapter: ml.lm2:6539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5913414ae700843a"></a>
## `global_avgpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_global_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * global_avgpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`global_avgpool_s`](../ml.lm2#L6557):**

```lm2
ml\nnom\global_avgpool_s(input_config)
```

**C implementation:** [nnom_global_pool.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-33)

Source: [nnom_global_pool.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-42) · [LMX adapter: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6551)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d037d947e3ca8563"></a>
## `global_maxpool_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_global_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * global_maxpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`global_maxpool_s`](../ml.lm2#L6564):**

```lm2
ml\nnom\global_maxpool_s(input_config)
```

**C implementation:** [nnom_global_pool.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-23)

Source: [nnom_global_pool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-40) · [LMX adapter: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6551) · [nnom_global_pool.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-41) · [LMX adapter: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6551)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_905a1895b075a791"></a>
## `global_pool_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t global_pool_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`global_pool_build`](../ml.lm2#L6930):**

```lm2
ml\nnom\global_pool_build(input_layer)
```

**C implementation:** [nnom_global_pool.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-106)

Source: [nnom_global_pool.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-37) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_global_pool.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-38) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_916786ad1381f1d6"></a>
## `global_sumpool_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_global_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * global_sumpool_s ( const nnom_global_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`global_sumpool_s`](../ml.lm2#L6570):**

```lm2
ml\nnom\global_sumpool_s(input_config)
```

**C implementation:** [nnom_global_pool.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_global_pool.c&lang=en#line-44)

Source: [nnom_global_pool.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_global_pool.h&lang=en#line-43) · [LMX adapter: ml.lm2:6551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6551)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_cead04f548dd7a16"></a>
## `gru_cell_build`

the state buffer and computational buffer shape of the cell

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t gru_cell_build ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`gru_cell_build`](../ml.lm2#L7142):**

```lm2
ml\nnom\gru_cell_build(input_cell)
```

**C implementation:** [nnom_gru_cell.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-59)

Source: [nnom_gru_cell.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-58) · [nnom_gru_cell.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-53) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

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

**Call shape [`gru_cell_free`](../ml.lm2#L7147):**

```lm2
ml\nnom\gru_cell_free(input_cell)
```

**C implementation:** [nnom_gru_cell.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-53)

Source: [nnom_gru_cell.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-52) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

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

**Call shape [`gru_cell_run`](../ml.lm2#L7152):**

```lm2
ml\nnom\gru_cell_run(input_cell)
```

**C implementation — source variants:** [nnom_gru_cell.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-119) · [nnom_gru_cell.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-231)

Source: [nnom_gru_cell.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-54) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2b8e9b65e34516af"></a>
## `gru_cell_s`

gru

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_gru_cell_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * gru_cell_s ( const nnom_gru_cell_config_t * config )
```

**Native result:** `nnom_rnn_cell_t *`.

**Call shape [`gru_cell_s`](../ml.lm2#L6582):**

```lm2
ml\nnom\gru_cell_s(input_config)
```

<a id="worked-capi_2b8e9b65e34516af"></a>
**LMX example · `gru_cell_s`**

Save the address returned by `gru_cell_s` and check it before accessing the data.

```lm2
@ml\nnom\nnom_rnn_cell_t: address := ml\nnom\gru_cell_s(config)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [nnom_gru_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_gru_cell.c&lang=en#line-27)

Source: [nnom_gru_cell.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-49) · [LMX adapter: ml.lm2:6575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575) · [nnom_gru_cell.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_gru_cell.h&lang=en#line-50) · [LMX adapter: ml.lm2:6575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6575)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_2509e8fcef52db6d"></a>
## `hwc2chw_q7`

deprecated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `nnom_3d_shape_t` | Three-dimensional tensor shape. † |
| `p_in` | `@q7_t` | Quantized input tensor in height-width-channel order. † |
| `p_out` | `@q7_t` | Destination tensor in channel-height-width order. † |

```c
void hwc2chw_q7 ( nnom_3d_shape_t shape , q7_t * p_in , q7_t * p_out )
```

**Native result:** `void`.

**Call shape [`hwc2chw_q7`](../ml.lm2#L4311):**

```lm2
ml\nnom\hwc2chw_q7(input_shape input_p_in input_p_out)
```

<details>
<summary>Details from the library documentation</summary>

(deprecated by tensor_hwc2chw version)
change format from CHW to HWC
the shape of the data, input data, output data

</details>

**C implementation:** [nnom_tensor.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-210)

Source: [nnom_tensor.c:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-207) · [nnom_tensor.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-46) · [LMX adapter: ml.lm2:4294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4294) · [nnom_tensor.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-47) · [LMX adapter: ml.lm2:4294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_eada87de9c55a63c"></a>
## `input_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t input_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`input_build`](../ml.lm2#L6936):**

```lm2
ml\nnom\input_build(input_layer)
```

**C implementation:** [nnom_input.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-111)

Source: [nnom_input.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-44) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_input.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-45) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_365637df43c4e0d0"></a>
## `input_run`

run

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t input_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`input_run`](../ml.lm2#L6942):**

```lm2
ml\nnom\input_run(input_layer)
```

**C implementation:** [nnom_input.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-126)

Source: [nnom_layers.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-151) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_input.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-46) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_797ff6c24f1b6fac"></a>
## `input_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_io_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * input_s ( const nnom_io_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`input_s`](../ml.lm2#L6593):**

```lm2
ml\nnom\input_s(input_config)
```

**C implementation:** [nnom_input.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_input.c&lang=en#line-22)

Source: [nnom_input.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-48) · [LMX adapter: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6587) · [nnom_input.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_input.h&lang=en#line-49) · [LMX adapter: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6587)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bb2833491776c71f"></a>
## `io_add_aux`

this function is to add a new IO to current inited IO input, the targeted IO that the new IO will be added to output , the new IO

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `targeted_io` | `@nnom_layer_io_t` | Input/output connection chain used to append or count auxiliary connections. † |

**LMX result type:** `@nnom_layer_io_t`.

```c
nnom_layer_io_t * io_add_aux ( nnom_layer_io_t * targeted_io )
```

**Native result:** `nnom_layer_io_t *`.

**Call shape [`io_add_aux`](../ml.lm2#L6792):**

```lm2
ml\nnom\io_add_aux(input_targeted_io)
```

**C implementation:** [nnom_layers.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-70)

Source: [nnom_layers.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-67) · [nnom_layers.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-36) · [LMX adapter: ml.lm2:6785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6785) · [nnom_layers.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-39) · [LMX adapter: ml.lm2:6785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6785)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5b1bb39781799f1d"></a>
## `io_init`

this function has to be used while assign a io for a layer. because the io needs to know who is its owner.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `owner_layer` | `@` | Layer recorded as the owner of the initialized input/output connection. † |
| `io` | `@nnom_layer_io_t` | Input/output connection record to initialize, including tensor, owner, hook, and auxiliary links. † |

**LMX result type:** `@nnom_layer_io_t`.

```c
nnom_layer_io_t * io_init ( void * owner_layer , nnom_layer_io_t * io )
```

**Native result:** `nnom_layer_io_t *`.

**Call shape [`io_init`](../ml.lm2#L4353):**

```lm2
ml\nnom\io_init(input_owner_layer input_io)
```

**C implementation:** [nnom_layers.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-61)

Source: [nnom_layers.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-59) · [nnom_layers.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-40) · [LMX adapter: ml.lm2:4344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4344)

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

**Call shape [`kernel`](../ml.lm2#L7265):**

```lm2
ml\nnom\kernel(input_h input_w)
```

**C implementation:** [nnom_layers.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-36)

Source: [nnom_layers.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-29) · [LMX adapter: ml.lm2:7252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7252)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_e6e93ebbba0b6e9a"></a>
## `local_1_minor_z_q15`

y = 1 - x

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

**Native result:** `void`.

**Call shape [`local_1_minor_z_q15`](../ml.lm2#L5659):**

```lm2
ml\nnom\local_1_minor_z_q15(input_src input_des input_dec_bit input_size)
```

**C implementation:** [nnom_local_q15.c:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1582)

Source: [nnom_local_q15.c:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1581) · [nnom_local.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-886) · [LMX adapter: ml.lm2:5648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5648) · [nnom_local.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-887) · [LMX adapter: ml.lm2:5648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5648)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:887 (nnom: local_1_minor_z_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-887) · [LMX adapter: ml.lm2:5648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5648)


<a id="method-capi_35ce1457cd6db1f8"></a>
## `local_add_q15`

add

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q15_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q15_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q15_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_add_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Native result:** `void`.

**Call shape [`local_add_q15`](../ml.lm2#L5623):**

```lm2
ml\nnom\local_add_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**C implementation:** [nnom_local_q15.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1496)

Source: [nnom_local.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-873) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610) · [nnom_local.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-874) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:874 (nnom: local_add_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-874) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610)


<a id="method-capi_25f0f68781d0f970"></a>
## `local_add_q7`

add

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q7_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q7_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q7_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_add_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Native result:** `void`.

**Call shape [`local_add_q7`](../ml.lm2#L5801):**

```lm2
ml\nnom\local_add_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**C implementation:** [nnom_local.c:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1552)

Source: [nnom_local.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-424) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788) · [nnom_local.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-425) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:425 (nnom: local_add_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-425) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788)


<a id="method-capi_5662552879bc013e"></a>
## `local_adv_relu_q15`

alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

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

**Native result:** `void`.

**Call shape [`local_adv_relu_q15`](../ml.lm2#L5591):**

```lm2
ml\nnom\local_adv_relu_q15(input_data input_negative_slope input_max input_threshold input_size)
```

**C implementation:** [nnom_local_q15.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1424)

Source: [nnom_local_q15.c:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1422) · [nnom_local.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-894) · [LMX adapter: ml.lm2:5578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5578)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:894 (nnom: local_adv_relu_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-894) · [LMX adapter: ml.lm2:5578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5578)


<a id="method-capi_d6b156f6fa4bf2d5"></a>
## `local_adv_relu_q7`

alpha in q7 format with dec_bit=7 max and threshold has the same Q format with the activation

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

**Native result:** `void`.

**Call shape [`local_adv_relu_q7`](../ml.lm2#L5769):**

```lm2
ml\nnom\local_adv_relu_q7(input_data input_alpha input_max input_threshold input_size)
```

**C implementation:** [nnom_local.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1520)

Source: [nnom_local.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1518) · [nnom_local.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-405) · [LMX adapter: ml.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5756) · [nnom_local.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-407) · [LMX adapter: ml.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5756)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:407 (nnom: local_adv_relu_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-407) · [LMX adapter: ml.lm2:5756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5756)


<a id="method-capi_1bed58d69db1baf4"></a>
## `local_avepool_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `output_shift` | `const: uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q15_CHW`](../ml.lm2#L4403):**

```lm2
ml\nnom\local_avepool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-65)

Source: [nnom_local.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-543) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-543) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-556) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-546) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-544) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-545) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-553) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-554) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-547) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-548) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-555) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-549) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-550) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-551) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-552) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:543 (nnom: local_avepool_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-543) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)


<a id="method-capi_5752fc759755568a"></a>
## `local_avepool_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `output_shift` | `const: uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q15_HWC`](../ml.lm2#L4423):**

```lm2
ml\nnom\local_avepool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-21)

Source: [nnom_local.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-527) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-527) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-540) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-530) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-528) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-529) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-537) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-538) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-531) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-532) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-539) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-533) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-534) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-535) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-536) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:527 (nnom: local_avepool_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-527) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)


<a id="method-capi_f1fee081f3f8de6d"></a>
## `local_avepool_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `output_shift` | `const: uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q7_CHW`](../ml.lm2#L4909):**

```lm2
ml\nnom\local_avepool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-67)

Source: [nnom_local.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-83) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-83) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-96) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-86) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-84) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-85) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-93) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-94) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-87) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-88) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-95) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-89) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-90) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-91) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-92) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:83 (nnom: local_avepool_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-83) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876)


<a id="method-capi_fa7b98d5cce8863b"></a>
## `local_avepool_q7_HWC`

Those functions/tables below are partially modifed from CMSIS-NN lib https://github.com/ARM-software/CMSIS_5

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `output_shift` | `const: uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_avepool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_avepool_q7_HWC`](../ml.lm2#L4930):**

```lm2
ml\nnom\local_avepool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-23)

Source: [nnom_local.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-64) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-67) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-67) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-80) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-70) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-68) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-69) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-77) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-78) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-71) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-72) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-79) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-73) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-74) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-75) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876) · [nnom_local.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-76) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:67 (nnom: local_avepool_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-67) · [LMX adapter: ml.lm2:4876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4876)


<a id="method-capi_d856c336749a3fe6"></a>
## `local_conv_trans_HWC_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @int8_t` | Quantized input feature-map data for the transposed convolution. † |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: uint16_t` | Left-shift bit count applied to bias before accumulation. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_conv_trans_HWC_q15_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_conv_trans_HWC_q15_nonsquare`](../ml.lm2#L4236):**

```lm2
ml\nnom\local_conv_trans_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local_q15.c:604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-604)

Source: [nnom_local.h:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-692) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-707) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-710) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-711) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-695) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-697) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-704) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-705) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-693) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-694) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-708) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-709) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-698) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-699) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-700) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-701) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-702) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-703) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190) · [nnom_local.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-696) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:692 (nnom: local_conv_trans_HWC_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-692) · [LMX adapter: ml.lm2:4190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4190)


<a id="method-capi_a270b6ea6a5b79aa"></a>
## `local_conv_trans_HWC_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @int8_t` | Quantized input feature-map data for the transposed convolution. † |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: uint16_t` | Left-shift bit count applied to bias before accumulation. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_conv_trans_HWC_q7_nonsquare ( const int8_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const uint16_t bias_shift , const uint16_t out_shift , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_conv_trans_HWC_q7_nonsquare`](../ml.lm2#L4185):**

```lm2
ml\nnom\local_conv_trans_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-605)

Source: [nnom_local.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-233) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-248) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-251) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-252) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-236) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-238) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-245) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-246) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-234) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-235) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-249) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-250) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-239) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-240) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-241) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-242) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-243) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-244) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139) · [nnom_local.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-237) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:233 (nnom: local_conv_trans_HWC_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-233) · [LMX adapter: ml.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4139)


<a id="method-capi_cfda8a7e6afdaeb4"></a>
## `local_convolve_CHW_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_CHW_q15_nonsquare`](../ml.lm2#L4688):**

```lm2
ml\nnom\local_convolve_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local_q15.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-497)

Source: [nnom_local.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-667) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-667) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-685) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-682) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-688) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-689) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-670) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-672) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-679) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-680) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-668) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-669) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-686) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-687) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-673) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-674) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-683) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-675) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-676) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-684) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-677) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-678) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-671) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:667 (nnom: local_convolve_CHW_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-667) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)


<a id="method-capi_efe2b540a0a51020"></a>
## `local_convolve_CHW_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_CHW_q7_nonsquare`](../ml.lm2#L5195):**

```lm2
ml\nnom\local_convolve_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-497)

Source: [nnom_local.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-208) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-208) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-226) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-223) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-229) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-230) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-211) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-213) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-220) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-221) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-209) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-210) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-227) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-228) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-214) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-215) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-224) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-216) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-217) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-225) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-218) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-219) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-212) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:208 (nnom: local_convolve_CHW_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-208) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)


<a id="method-capi_aae3cce675cf2043"></a>
## `local_convolve_HWC_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_HWC_q15_nonsquare`](../ml.lm2#L4715):**

```lm2
ml\nnom\local_convolve_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local_q15.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-420)

Source: [nnom_local.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-643) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-643) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-661) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-658) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-664) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-665) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-646) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-648) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-655) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-656) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-644) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-645) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-662) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-663) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-649) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-650) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-659) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-651) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-652) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-660) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-653) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-654) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-647) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:643 (nnom: local_convolve_HWC_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-643) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)


<a id="method-capi_7a70ab1e9c57dd75"></a>
## `local_convolve_HWC_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_convolve_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_convolve_HWC_q7_nonsquare`](../ml.lm2#L5222):**

```lm2
ml\nnom\local_convolve_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-421)

Source: [nnom_local.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-183) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-183) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-201) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-198) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-204) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-205) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-186) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-188) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-195) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-196) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-184) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-185) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-202) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-203) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-189) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-190) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-199) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-191) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-192) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-200) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-193) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-194) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-187) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:183 (nnom: local_convolve_HWC_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-183) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)


<a id="method-capi_5567691e640b7c7b"></a>
## `local_cropping_CHW_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_CHW_q15`](../ml.lm2#L4590):**

```lm2
ml\nnom\local_cropping_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local_q15.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-985)

Source: [nnom_local.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-800) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-800) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-808) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-803) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-801) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-802) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-809) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-805) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-806) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-807) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-804) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:800 (nnom: local_cropping_CHW_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-800) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)


<a id="method-capi_662a5b23e56c19ef"></a>
## `local_cropping_CHW_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_CHW_q7`](../ml.lm2#L5097):**

```lm2
ml\nnom\local_cropping_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-985)

Source: [nnom_local.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-341) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-341) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-349) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-344) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-342) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-343) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-350) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-346) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-347) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-348) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-345) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:341 (nnom: local_cropping_CHW_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-341) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)


<a id="method-capi_766c3d1b6c398061"></a>
## `local_cropping_HWC_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_HWC_q15`](../ml.lm2#L4605):**

```lm2
ml\nnom\local_cropping_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local_q15.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-952)

Source: [nnom_local.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-788) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-788) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-796) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-791) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-789) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-790) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-797) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-793) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-794) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-795) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-792) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:788 (nnom: local_cropping_HWC_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-788) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)


<a id="method-capi_a69114c43f0fb0a3"></a>
## `local_cropping_HWC_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_cropping_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_cropping_HWC_q7`](../ml.lm2#L5112):**

```lm2
ml\nnom\local_cropping_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-952)

Source: [nnom_local.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-329) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-329) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-337) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-332) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-330) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-331) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-338) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-334) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-335) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-336) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-333) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:329 (nnom: local_cropping_HWC_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-329) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)


<a id="method-capi_d2897f108f255f7e"></a>
## `local_depthwise_separable_conv_CHW_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_CHW_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_CHW_q15_nonsquare`](../ml.lm2#L4742):**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local_q15.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-796)

Source: [nnom_local.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-739) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-739) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-757) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-754) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-760) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-761) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-742) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-744) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-751) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-752) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-740) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-741) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-758) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-759) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-745) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-746) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-755) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-747) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-748) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-756) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-749) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-750) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-743) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:739 (nnom: local_depthwise_separable_conv_CHW_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-739) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)


<a id="method-capi_7fc4c3d2e3704bf6"></a>
## `local_depthwise_separable_conv_CHW_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_CHW_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_CHW_q7_nonsquare`](../ml.lm2#L5249):**

```lm2
ml\nnom\local_depthwise_separable_conv_CHW_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local.c:794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-794)

Source: [nnom_local.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-280) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-280) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-298) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-295) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-301) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-302) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-283) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-285) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-292) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-293) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-281) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-282) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-299) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-300) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-286) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-287) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-296) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-288) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-289) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-297) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-290) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-291) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-284) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:280 (nnom: local_depthwise_separable_conv_CHW_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-280) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)


<a id="method-capi_21748bc3c4387762"></a>
## `local_depthwise_separable_conv_HWC_q15_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_HWC_q15_nonsquare ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_HWC_q15_nonsquare`](../ml.lm2#L4769):**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q15_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local_q15.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-724)

Source: [nnom_local.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-714) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-714) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-732) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-729) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-735) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-736) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-717) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-719) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-726) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-727) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-715) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-716) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-733) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-734) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-720) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-721) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-730) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-722) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-723) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-731) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-724) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-725) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640) · [nnom_local.h:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-718) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:714 (nnom: local_depthwise_separable_conv_HWC_q15_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-714) · [LMX adapter: ml.lm2:4640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4640)


<a id="method-capi_f7c0467fd2f7dc53"></a>
## `local_depthwise_separable_conv_HWC_q7_nonsquare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `wt` | `const: @q7_t` | kernel weights |
| `ch_im_out` | `const: uint16_t` | number of filters, i.e., output image channels |
| `dim_kernel_x` | `const: uint16_t` | filter kernel size x |
| `dim_kernel_y` | `const: uint16_t` | filter kernel size y |
| `padding_x` | `const: uint16_t` | padding sizes x |
| `padding_y` | `const: uint16_t` | padding sizes y |
| `stride_x` | `const: uint16_t` | stride x |
| `stride_y` | `const: uint16_t` | stride y |
| `dilation_x` | `const: uint16_t` | dilation x |
| `dilation_y` | `const: uint16_t` | dilation y |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `bias_shift` | `const: @nnom_qformat_param_t` | bias shifts |
| `out_shift` | `const: @nnom_qformat_param_t` | output shift |
| `q_type` | `const: nnom_qtype_t` | per channel or per tensor |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y |
| `bufferA` | `@q15_t` | buffer space for input |
| `bufferB` | `@q7_t` | buffer space for output |

```c
void local_depthwise_separable_conv_HWC_q7_nonsquare ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const q7_t * wt , const uint16_t ch_im_out , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dilation_x , const uint16_t dilation_y , const q7_t * bias , const nnom_qformat_param_t * bias_shift , const nnom_qformat_param_t * out_shift , const nnom_qtype_t q_type , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q15_t * bufferA , q7_t * bufferB )
```

**Native result:** `void`.

**Call shape [`local_depthwise_separable_conv_HWC_q7_nonsquare`](../ml.lm2#L5276):**

```lm2
ml\nnom\local_depthwise_separable_conv_HWC_q7_nonsquare(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_wt input_ch_im_out input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dilation_x input_dilation_y input_bias input_bias_shift input_out_shift input_q_type input_Im_out input_dim_im_out_x input_dim_im_out_y input_bufferA input_bufferB)
```

**C implementation:** [nnom_local.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-722)

Source: [nnom_local.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-255) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-255) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-273) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-270) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-276) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-277) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-258) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-260) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-267) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-268) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-256) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-257) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-274) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-275) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-261) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-262) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-271) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-263) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-264) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-272) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-265) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-266) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147) · [nnom_local.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-259) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:255 (nnom: local_depthwise_separable_conv_HWC_q7_nonsquare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-255) · [LMX adapter: ml.lm2:5147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5147)


<a id="method-capi_133c764da66c1ea2"></a>
## `local_dot_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q15_t` | pointer to vector |
| `pM` | `const: @q15_t` | pointer to matrix |
| `dim_vec` | `const: uint16_t` | length of the vector |
| `num_of_rows` | `const: uint16_t` | numCol of A |
| `out_shift` | `const: uint16_t` | amount of right-shift for output |
| `pOut` | `@q15_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q15 ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q15`](../ml.lm2#L4804):**

```lm2
ml\nnom\local_dot_q15(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**C implementation:** [nnom_local_q15.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1016)

Source: [nnom_local.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-813) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790) · [nnom_local.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-815) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790) · [nnom_local.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-816) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790) · [nnom_local.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-817) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790) · [nnom_local.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-814) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790) · [nnom_local.h:813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-813) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:813 (nnom: local_dot_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-813) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790)


<a id="method-capi_d189fe571d39b18f"></a>
## `local_dot_q15_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q15_t` | Input feature vector multiplied by the weight matrix. † |
| `pM` | `const: @q15_t` | Weight-matrix coefficients producing one result per output row. † |
| `dim_vec` | `const: uint16_t` | Length of the input vector and each matrix row. † |
| `num_of_rows` | `const: uint16_t` | Number of weight-matrix rows and output vector elements. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `pOut` | `@q15_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q15_opt ( const q15_t * pV , const q15_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q15_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q15_opt`](../ml.lm2#L4814):**

```lm2
ml\nnom\local_dot_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**C implementation:** [nnom_local_q15.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1034)

Source: [nnom_local.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-820) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:820 (nnom: local_dot_q15_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-820) · [LMX adapter: ml.lm2:4790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4790)


<a id="method-capi_e465bd1f2dd310f1"></a>
## `local_dot_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q7_t` | pointer to vector |
| `pM` | `const: @q7_t` | pointer to matrix |
| `dim_vec` | `const: uint16_t` | length of the vector |
| `num_of_rows` | `const: uint16_t` | numCol of A |
| `out_shift` | `const: uint16_t` | amount of right-shift for output |
| `pOut` | `@q7_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q7`](../ml.lm2#L5308):**

```lm2
ml\nnom\local_dot_q7(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**C implementation:** [nnom_local.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1120)

Source: [nnom_local.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-381) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-383) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-384) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-385) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-382) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-381) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:381 (nnom: local_dot_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-381) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294)


<a id="method-capi_0066e4d819140266"></a>
## `local_dot_q7_opt`

matrix dot, it takes reorderd weight as input, (see dense layer for detail. this is basiclly a dense opt without bias)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q7_t` | pointer to vector |
| `pM` | `const: @q7_t` | pointer to matrix |
| `dim_vec` | `const: uint16_t` | length of the vector |
| `num_of_rows` | `const: uint16_t` | numCol of A |
| `out_shift` | `const: uint16_t` | amount of right-shift for output |
| `pOut` | `@q7_t` | Output vector receiving quantized matrix-vector products. † |

```c
void local_dot_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t out_shift , q7_t * pOut )
```

**Native result:** `void`.

**Call shape [`local_dot_q7_opt`](../ml.lm2#L5320):**

```lm2
ml\nnom\local_dot_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_out_shift input_pOut)
```

**C implementation:** [nnom_local.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1016)

Source: [nnom_local.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-372) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-374) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-376) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-377) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-378) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-375) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294) · [nnom_local.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-374) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:374 (nnom: local_dot_q7_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-374) · [LMX adapter: ml.lm2:5294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5294)


<a id="method-capi_8afbdfa0d3fbb5bd"></a>
## `local_fully_connected_mat_q7_vec_q15`

original implementation this support none bias, the it will perform like a dot. set the `bias=NULL` to work

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q15_t` | pointer to vector |
| `pM` | `const: @q7_t` | pointer to matrix |
| `dim_vec` | `const: uint16_t` | length of the vector |
| `num_of_rows` | `const: uint16_t` | numCol of A |
| `bias_shift` | `const: uint16_t` | amount of left-shift for bias |
| `out_shift` | `const: uint16_t` | amount of right-shift for output |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q15_t` | output |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_mat_q7_vec_q15 ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_mat_q7_vec_q15`](../ml.lm2#L4841):**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**C implementation:** [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236)

Source: [nnom_local.h:827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-827) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-830) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-834) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-832) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-833) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-835) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-831) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-837) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-830) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:830 (nnom: local_fully_connected_mat_q7_vec_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-830) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819)


<a id="method-capi_68d40c0480e847a0"></a>
## `local_fully_connected_mat_q7_vec_q15_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q15_t` | Input feature vector multiplied by the weight matrix. † |
| `pM` | `const: @q7_t` | Weight-matrix coefficients producing one result per output row. † |
| `dim_vec` | `const: uint16_t` | Length of the input vector and each matrix row. † |
| `num_of_rows` | `const: uint16_t` | Number of weight-matrix rows and output vector elements. † |
| `bias_shift` | `const: uint16_t` | Left-shift bit count applied to bias before accumulation. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q15_t` | Output vector receiving quantized matrix-vector products. † |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_mat_q7_vec_q15_opt ( const q15_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q15_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_mat_q7_vec_q15_opt`](../ml.lm2#L4855):**

```lm2
ml\nnom\local_fully_connected_mat_q7_vec_q15_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**C implementation:** [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

Source: [nnom_local.h:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-842) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:842 (nnom: local_fully_connected_mat_q7_vec_q15_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-842) · [LMX adapter: ml.lm2:4819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4819)


<a id="method-capi_2a6f974d7f1c7032"></a>
## `local_fully_connected_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q7_t` | pointer to vector |
| `pM` | `const: @q7_t` | pointer to matrix |
| `dim_vec` | `const: uint16_t` | length of the vector |
| `num_of_rows` | `const: uint16_t` | numCol of A |
| `bias_shift` | `const: uint16_t` | amount of left-shift for bias |
| `out_shift` | `const: uint16_t` | amount of right-shift for output |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q7_t` | output operand |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_q7 ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_q7`](../ml.lm2#L5346):**

```lm2
ml\nnom\local_fully_connected_q7(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**C implementation:** [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264)

Source: [nnom_local.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-363) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-367) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-365) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-366) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-368) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-364) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-369) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-363) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:363 (nnom: local_fully_connected_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-363) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325)

<a id="scenario-more_science_quantized_dense_relu"></a>
**A quantized dense layer and ReLU**

For input [2,4], use integer weight rows [3,1] and [−3,−1]. A one-bit output shift divides the accumulated sums by 2; ReLU then replaces negative values with zero.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/ml.lm2"

QuantizedDenseRelu:
    return: int
    run:
        [2]int8_t: input := [2, 4]
        [4]int8_t: weights := [3, 1, -3, -1]
        [2]int8_t: bias := [0, 0]
        [2]int8_t: output
        ml\local_fully_connected_q7(@input[0] @weights[0] 2 2 0 1 @bias[0] @output[0] 0)
        Standard\assert(output[0] = 5 && output[1] = -5)
        ml\local_relu_q7(@output[0] 2)
        Standard\assert(output[0] = 5 && output[1] = 0)
        Standard\puts("quantized dense = [5, -5]; ReLU = [5, 0]")
        return: 0
```

The dense layer returns [5,−5], and ReLU leaves [5,0]. This example operates on integer codes without loading a model.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_quantized_dense_relu.lm3&lang=en&ref=main#line-1)


<a id="method-capi_befe592940661307"></a>
## `local_fully_connected_q7_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pV` | `const: @q7_t` | pointer to vector |
| `pM` | `const: @q7_t` | pointer to matrix |
| `dim_vec` | `const: uint16_t` | length of the vector |
| `num_of_rows` | `const: uint16_t` | numCol of A |
| `bias_shift` | `const: uint16_t` | amount of left-shift for bias |
| `out_shift` | `const: uint16_t` | amount of right-shift for output |
| `bias` | `const: @q7_t` | Bias value for each output channel or row, aligned to the accumulator with bias_shift. † |
| `pOut` | `@q7_t` | output operand |
| `vec_buffer` | `@q15_t` | Compatibility workspace parameter; the retained local C implementations do not use this buffer. † |

```c
void local_fully_connected_q7_opt ( const q7_t * pV , const q7_t * pM , const uint16_t dim_vec , const uint16_t num_of_rows , const uint16_t bias_shift , const uint16_t out_shift , const q7_t * bias , q7_t * pOut , q15_t * vec_buffer )
```

**Native result:** `void`.

**Call shape [`local_fully_connected_q7_opt`](../ml.lm2#L5360):**

```lm2
ml\nnom\local_fully_connected_q7_opt(input_pV input_pM input_dim_vec input_num_of_rows input_bias_shift input_out_shift input_bias input_pOut input_vec_buffer)
```

**C implementation:** [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138)

Source: [nnom_local.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-353) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-357) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-355) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-356) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-358) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-354) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-359) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-353) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325) · [nnom_local.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1264) · [nnom_local.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1138) · [nnom_local_q15.c:1236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1236) · [nnom_local_q15.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1118)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:353 (nnom: local_fully_connected_q7_opt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-353) · [LMX adapter: ml.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5325)


<a id="method-capi_f4e2f9cb4d15b702"></a>
## `local_hard_sigmoid_q15`

hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_sigmoid_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

**Native result:** `void`.

**Call shape [`local_hard_sigmoid_q15`](../ml.lm2#L5684):**

```lm2
ml\nnom\local_hard_sigmoid_q15(input_data input_size input_dec_bit)
```

**C implementation:** [nnom_local_q15.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1337)

Source: [nnom_local_q15.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1333) · [nnom_local.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-890) · [LMX adapter: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5675)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:890 (nnom: local_hard_sigmoid_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-890) · [LMX adapter: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5675)


<a id="method-capi_dcf8fd45aefc8217"></a>
## `local_hard_sigmoid_q7`

hard sigmoid, y=-1 if x < -2.5 y=1 if x > 2.5 otherwise y = 0.2 * x + 0.5 (y=0.20315 * x + 0.5)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

**Native result:** `void`.

**Call shape [`local_hard_sigmoid_q7`](../ml.lm2#L5847):**

```lm2
ml\nnom\local_hard_sigmoid_q7(input_data input_size input_dec_bit)
```

**C implementation:** [nnom_local.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1363)

Source: [nnom_local.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1359) · [nnom_local.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-409) · [LMX adapter: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5838) · [nnom_local.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-413) · [LMX adapter: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5838)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:413 (nnom: local_hard_sigmoid_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-413) · [LMX adapter: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5838)


<a id="method-capi_78619ad717deac22"></a>
## `local_hard_tanh_q15`

hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_tanh_q15 ( q15_t * data , uint32_t size , int16_t dec_bit )
```

**Native result:** `void`.

**Call shape [`local_hard_tanh_q15`](../ml.lm2#L5692):**

```lm2
ml\nnom\local_hard_tanh_q15(input_data input_size input_dec_bit)
```

**C implementation:** [nnom_local_q15.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1361)

Source: [nnom_local_q15.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1357) · [nnom_local.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-891) · [LMX adapter: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5675)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:891 (nnom: local_hard_tanh_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-891) · [LMX adapter: ml.lm2:5675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5675)


<a id="method-capi_cfb7cef443388be2"></a>
## `local_hard_tanh_q7`

hard tanh y=-1 if x < -1 y=1 if x > 1 otherwise y = x

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `dec_bit` | `int16_t` | Number of fractional bits used to interpret fixed-point values and constants. † |

```c
void local_hard_tanh_q7 ( q7_t * data , uint32_t size , int16_t dec_bit )
```

**Native result:** `void`.

**Call shape [`local_hard_tanh_q7`](../ml.lm2#L5855):**

```lm2
ml\nnom\local_hard_tanh_q7(input_data input_size input_dec_bit)
```

**C implementation:** [nnom_local.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1387)

Source: [nnom_local.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1383) · [nnom_local.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-415) · [LMX adapter: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5838) · [nnom_local.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-419) · [LMX adapter: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5838)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:419 (nnom: local_hard_tanh_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-419) · [LMX adapter: ml.lm2:5838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5838)


<a id="method-capi_b2ed661f65366bdc"></a>
## `local_leaky_relu_q15`

alpha in q7 format with dec_bit=7

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q15_t` | Activation vector transformed in place. † |
| `alpha` | `q7_t` | Negative-branch slope encoded with seven fractional bits. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_leaky_relu_q15 ( q15_t * data , q7_t alpha , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_leaky_relu_q15`](../ml.lm2#L5605):**

```lm2
ml\nnom\local_leaky_relu_q15(input_data input_alpha input_size)
```

**C implementation:** [nnom_local_q15.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1409)

Source: [nnom_local_q15.c:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1408) · [nnom_local.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-893) · [LMX adapter: ml.lm2:5596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5596)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:893 (nnom: local_leaky_relu_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-893) · [LMX adapter: ml.lm2:5596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5596)


<a id="method-capi_dc063375ee6308c8"></a>
## `local_leaky_relu_q7`

leaky relu

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `alpha` | `q7_t` | Negative-branch slope encoded with seven fractional bits. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_leaky_relu_q7 ( q7_t * data , q7_t alpha , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_leaky_relu_q7`](../ml.lm2#L5783):**

```lm2
ml\nnom\local_leaky_relu_q7(input_data input_alpha input_size)
```

<details>
<summary>Details from the library documentation</summary>

alpha in q7 format with dec_bit=7

</details>

**C implementation:** [nnom_local.c:1505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1505)

Source: [nnom_local.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1504) · [nnom_local.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-402) · [LMX adapter: ml.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5774) · [nnom_local.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-403) · [LMX adapter: ml.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5774)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:403 (nnom: local_leaky_relu_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-403) · [LMX adapter: ml.lm2:5774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5774)


<a id="method-capi_408d82f162886641"></a>
## `local_maxpool_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q15_CHW`](../ml.lm2#L4542):**

```lm2
ml\nnom\local_maxpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-156)

Source: [nnom_local.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-574) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-574) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-586) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-577) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-575) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-576) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-584) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-585) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-578) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-579) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-580) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-581) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-582) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-583) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:574 (nnom: local_maxpool_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-574) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511)


<a id="method-capi_f443cabe83bb9114"></a>
## `local_maxpool_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q15_HWC`](../ml.lm2#L4561):**

```lm2
ml\nnom\local_maxpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-112)

Source: [nnom_local.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-559) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-559) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-571) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-562) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-560) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-561) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-569) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-570) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-563) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-564) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-565) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-566) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-567) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511) · [nnom_local.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-568) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:559 (nnom: local_maxpool_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-559) · [LMX adapter: ml.lm2:4511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4511)


<a id="method-capi_4ffc1ce146e3a577"></a>
## `local_maxpool_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q7_CHW`](../ml.lm2#L4966):**

```lm2
ml\nnom\local_maxpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-158)

Source: [nnom_local.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-115) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-115) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-127) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-118) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-116) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-117) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-125) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-126) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-119) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-120) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-121) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-122) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-123) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-124) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:115 (nnom: local_maxpool_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-115) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)


<a id="method-capi_4adb7d56989960f2"></a>
## `local_maxpool_q7_HWC`

modified from CMSIS-NN test_ref

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_maxpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_maxpool_q7_HWC`](../ml.lm2#L4986):**

```lm2
ml\nnom\local_maxpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-114)

Source: [nnom_local.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-99) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-100) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-100) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-112) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-103) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-101) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-102) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-110) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-111) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-104) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-105) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-106) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-107) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-108) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-109) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [C source: nnom_local.h:100 (nnom: local_maxpool_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-100) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)


<a id="method-capi_ab994b9a68ea22f5"></a>
## `local_mult_q15`

matrix ops q15

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q15_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q15_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q15_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_mult_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Native result:** `void`.

**Call shape [`local_mult_q15`](../ml.lm2#L5633):**

```lm2
ml\nnom\local_mult_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**C implementation:** [nnom_local_q15.c:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1481)

Source: [nnom_local_q15.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1480) · [nnom_local.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-871) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:871 (nnom: local_mult_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-871) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610)


<a id="method-capi_12671a65615b7f43"></a>
## `local_mult_q7`

matrix ops

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q7_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q7_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q7_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_mult_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Native result:** `void`.

**Call shape [`local_mult_q7`](../ml.lm2#L5811):**

```lm2
ml\nnom\local_mult_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**C implementation:** [nnom_local.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1537)

Source: [nnom_local.c:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1536) · [nnom_local.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-421) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788) · [nnom_local.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-422) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:422 (nnom: local_mult_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-422) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788)


<a id="method-capi_c3de18ac2dffebc1"></a>
## `local_multiple_add_q15`

matrix operation Q15

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q15_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const: int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q15_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_add_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_add_q15`](../ml.lm2#L5553):**

```lm2
ml\nnom\local_multiple_add_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**C implementation:** [nnom_local_q15.c:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1527)

Source: [nnom_local.h:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-852) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539) · [nnom_local.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-853) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:853 (nnom: local_multiple_add_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-853) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539)


<a id="method-capi_e400495a2f4b932d"></a>
## `local_multiple_add_q7`

take multiple blocks (>2) as input

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q7_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const: int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q7_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_add_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_add_q7`](../ml.lm2#L5731):**

```lm2
ml\nnom\local_multiple_add_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**C implementation:** [nnom_local.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1584)

Source: [nnom_local.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-430) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717) · [nnom_local.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-431) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:431 (nnom: local_multiple_add_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-431) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717)


<a id="method-capi_7b41d6f7cb8a8d1a"></a>
## `local_multiple_mult_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q15_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const: int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q15_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_mult_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_mult_q15`](../ml.lm2#L5563):**

```lm2
ml\nnom\local_multiple_mult_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**C implementation:** [nnom_local_q15.c:1545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1545)

Source: [nnom_local.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-859) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:859 (nnom: local_multiple_mult_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-859) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539)


<a id="method-capi_26ca8bca21f5b1b0"></a>
## `local_multiple_mult_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q7_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const: int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q7_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_mult_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_mult_q7`](../ml.lm2#L5741):**

```lm2
ml\nnom\local_multiple_mult_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**C implementation:** [nnom_local.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1602)

Source: [nnom_local.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-437) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:437 (nnom: local_multiple_mult_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-437) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717)


<a id="method-capi_a95edd4ff8d33653"></a>
## `local_multiple_sub_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q15_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const: int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q15_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_sub_q15 ( q15_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q15_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_sub_q15`](../ml.lm2#L5573):**

```lm2
ml\nnom\local_multiple_sub_q15(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**C implementation:** [nnom_local_q15.c:1563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1563)

Source: [nnom_local.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-865) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:865 (nnom: local_multiple_sub_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-865) · [LMX adapter: ml.lm2:5539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5539)


<a id="method-capi_5a6a737658dea3b3"></a>
## `local_multiple_sub_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_dst` | `@q7_t` | Destination vector for the elementwise combination of all input blocks. † |
| `out_shift` | `const: int16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `block_size` | `uint32_t` | Number of fixed-point elements in each input/output block. † |
| `num_block` | `uint32_t` | Number of input blocks combined elementwise. † |
| `p_src` | `@@q7_t` | Array of input-block pointers; subtraction starts from the first block and subtracts subsequent blocks. † |

```c
void local_multiple_sub_q7 ( q7_t * p_dst , const int16_t out_shift , uint32_t block_size , uint32_t num_block , q7_t * * p_src )
```

**Native result:** `void`.

**Call shape [`local_multiple_sub_q7`](../ml.lm2#L5751):**

```lm2
ml\nnom\local_multiple_sub_q7(input_p_dst input_out_shift input_block_size input_num_block input_p_src)
```

**C implementation:** [nnom_local.c:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1620)

Source: [nnom_local.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-443) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:443 (nnom: local_multiple_sub_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-443) · [LMX adapter: ml.lm2:5717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5717)


<a id="method-capi_af565c87001dd118"></a>
## `local_q15_to_q7`

q15 shift to q7

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @q15_t` | Source fixed-point vector to convert to the other storage width. † |
| `des` | `@q7_t` | Destination vector for the converted fixed-point values. † |
| `shift` | `uint32_t` | Right-shift bit count before narrowing each value to q7. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_q15_to_q7 ( const q15_t * src , q7_t * des , uint32_t shift , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_q15_to_q7`](../ml.lm2#L4871):**

```lm2
ml\nnom\local_q15_to_q7(input_src input_des input_shift input_size)
```

<details>
<summary>Details from the library documentation</summary>

right shift q15 to q7

</details>

**C implementation:** [nnom_local.c:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1680)

Source: [nnom_local.c:1679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1679) · [nnom_local.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-883) · [LMX adapter: ml.lm2:4860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4860) · [nnom_local.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-884) · [LMX adapter: ml.lm2:4860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4860)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:884 (nnom: local_q15_to_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-884) · [LMX adapter: ml.lm2:4860](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4860)


<a id="method-capi_909686fa87dd70c8"></a>
## `local_q7_to_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @q7_t` | Source fixed-point vector to convert to the other storage width. † |
| `des` | `@q15_t` | Destination vector for the converted fixed-point values. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_q7_to_q15 ( const q7_t * src , q15_t * des , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_q7_to_q15`](../ml.lm2#L5373):**

```lm2
ml\nnom\local_q7_to_q15(input_src input_des input_size)
```

**C implementation:** [nnom_local.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1659)

Source: [nnom_local.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-881) · [LMX adapter: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5365)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:881 (nnom: local_q7_to_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-881) · [LMX adapter: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5365)


<a id="method-capi_6a90022faed36907"></a>
## `local_q7_to_q15_no_shift`

Convert Q7 to Q15

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @q7_t` | Source fixed-point vector to convert to the other storage width. † |
| `des` | `@q15_t` | Destination vector for the converted fixed-point values. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_q7_to_q15_no_shift ( const q7_t * src , q15_t * des , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_q7_to_q15_no_shift`](../ml.lm2#L5381):**

```lm2
ml\nnom\local_q7_to_q15_no_shift(input_src input_des input_size)
```

**C implementation:** [nnom_local.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1639)

Source: [nnom_local.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-879) · [LMX adapter: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5365) · [nnom_local.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-880) · [LMX adapter: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5365)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:880 (nnom: local_q7_to_q15_no_shift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-880) · [LMX adapter: ml.lm2:5365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5365)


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

**Call shape [`local_relu_q15`](../ml.lm2#L5670):**

```lm2
ml\nnom\local_relu_q15(input_data input_size)
```

**C implementation:** [nnom_local_q15.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1397)

Source: [nnom_local.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-892) · [LMX adapter: ml.lm2:5664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5664)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:892 (nnom: local_relu_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-892) · [LMX adapter: ml.lm2:5664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5664)


<a id="method-capi_b200530f3662577b"></a>
## `local_relu_q7`

relu

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_relu_q7 ( q7_t * data , uint32_t size )
```

**Native result:** `void`.

**Call shape [`local_relu_q7`](../ml.lm2#L5833):**

```lm2
ml\nnom\local_relu_q7(input_data input_size)
```

**C implementation:** [nnom_local.c:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1493)

Source: [nnom_local.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-399) · [LMX adapter: ml.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5826) · [nnom_local.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-400) · [LMX adapter: ml.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5826)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [C source: nnom_local.h:400 (nnom: local_relu_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-400) · [LMX adapter: ml.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5826)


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

**Call shape [`local_sigmoid_q15`](../ml.lm2#L5705):**

```lm2
ml\nnom\local_sigmoid_q15(input_data input_size input_int_width)
```

**C implementation:** [nnom_local_q15.c:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1470)

Source: [nnom_local.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-895) · [LMX adapter: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5697)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:895 (nnom: local_sigmoid_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-895) · [LMX adapter: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5697)


<a id="method-capi_adc607277fd0289a"></a>
## `local_sigmoid_q7`

sigmoid

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `int_width` | `int16_t` | Integer-bit width of the activation input used to scale the lookup-table index. † |

```c
void local_sigmoid_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

**Native result:** `void`.

**Call shape [`local_sigmoid_q7`](../ml.lm2#L5868):**

```lm2
ml\nnom\local_sigmoid_q7(input_data input_size input_int_width)
```

**C implementation:** [nnom_local.c:1423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1423)

Source: [nnom_local.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-393) · [LMX adapter: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5859) · [nnom_local.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-394) · [LMX adapter: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5859)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:394 (nnom: local_sigmoid_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-394) · [LMX adapter: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5859)


<a id="method-capi_542cee777b1c4e32"></a>
## `local_softmax_q15`

This softmax is a copy from ARM CMSIS implimentation as it was efficient and written in pure-C. original implementation: https://github.com/ARM-software/CMSIS_5/blob/develop/CMSIS/NN/Source/SoftmaxFunctions/arm_softmax_q15.c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vec_in` | `const: @q15_t` | Input score vector for fixed-point softmax. † |
| `dim_vec` | `const: uint16_t` | Number of scores and output classes in the vector. † |
| `p_out` | `@q15_t` | Destination for quantized softmax output values. † |

```c
void local_softmax_q15 ( const q15_t * vec_in , const uint16_t dim_vec , q15_t * p_out )
```

**Native result:** `void`.

**Call shape [`local_softmax_q15`](../ml.lm2#L4785):**

```lm2
ml\nnom\local_softmax_q15(input_vec_in input_dim_vec input_p_out)
```

**C implementation:** [nnom_local_q15.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1277)

Source: [nnom_local_q15.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1275) · [nnom_local.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-889) · [LMX adapter: ml.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4774)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:889 (nnom: local_softmax_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-889) · [LMX adapter: ml.lm2:4774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4774)


<a id="method-capi_c02dcdd3d953a14c"></a>
## `local_softmax_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vec_in` | `const: @q7_t` | Input score vector for fixed-point softmax. † |
| `dim_vec` | `const: uint32_t` | Number of scores and output classes in the vector. † |
| `p_out` | `@q7_t` | Destination for quantized softmax output values. † |

```c
void local_softmax_q7 ( const q7_t * vec_in , const uint32_t dim_vec , q7_t * p_out )
```

**Native result:** `void`.

**Call shape [`local_softmax_q7`](../ml.lm2#L5289):**

```lm2
ml\nnom\local_softmax_q7(input_vec_in input_dim_vec input_p_out)
```

**C implementation:** [nnom_local.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1300)

Source: [nnom_local.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-391) · [LMX adapter: ml.lm2:5281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5281)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:391 (nnom: local_softmax_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-391) · [LMX adapter: ml.lm2:5281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5281)


<a id="method-capi_194e08b040fb2252"></a>
## `local_sub_q15`

sub

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q15_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q15_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q15_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_sub_q15 ( q15_t * pSrcA , q15_t * pSrcB , q15_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Native result:** `void`.

**Call shape [`local_sub_q15`](../ml.lm2#L5643):**

```lm2
ml\nnom\local_sub_q15(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**C implementation:** [nnom_local_q15.c:1511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1511)

Source: [nnom_local.h:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-876) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610) · [nnom_local.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-877) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:877 (nnom: local_sub_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-877) · [LMX adapter: ml.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5610)


<a id="method-capi_8674fc489d694411"></a>
## `local_sub_q7`

sub

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pSrcA` | `@q7_t` | First fixed-point input vector; subtraction computes pSrcA minus pSrcB. † |
| `pSrcB` | `@q7_t` | Second fixed-point input vector, used element by element with pSrcA. † |
| `pDst` | `@q7_t` | Destination for the shifted and saturated elementwise arithmetic result. † |
| `out_shift` | `const: uint16_t` | Right-shift bit count used to requantize the accumulated output. † |
| `blockSize` | `uint32_t` | Number of fixed-point elements to process. † |

```c
void local_sub_q7 ( q7_t * pSrcA , q7_t * pSrcB , q7_t * pDst , const uint16_t out_shift , uint32_t blockSize )
```

**Native result:** `void`.

**Call shape [`local_sub_q7`](../ml.lm2#L5821):**

```lm2
ml\nnom\local_sub_q7(input_pSrcA input_pSrcB input_pDst input_out_shift input_blockSize)
```

**C implementation:** [nnom_local.c:1567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1567)

Source: [nnom_local.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-427) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788) · [nnom_local.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-428) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:428 (nnom: local_sub_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-428) · [LMX adapter: ml.lm2:5788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5788)


<a id="method-capi_40b437190c6ce622"></a>
## `local_sumpool_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `output_shift` | `const: uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q15_CHW`](../ml.lm2#L4443):**

```lm2
ml\nnom\local_sumpool_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-277)

Source: [nnom_local.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-605) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-605) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-618) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-608) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-606) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-607) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-615) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-616) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-609) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-610) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-617) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-611) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-612) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-613) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-614) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:605 (nnom: local_sumpool_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-605) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)


<a id="method-capi_7a90846fde5fd2d4"></a>
## `local_sumpool_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `output_shift` | `const: uint16_t` | output right shift |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , const uint16_t output_shift , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q15_HWC`](../ml.lm2#L4463):**

```lm2
ml\nnom\local_sumpool_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_output_shift input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-203)

Source: [nnom_local.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-589) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-589) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-602) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-592) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-590) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-591) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-599) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-600) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-593) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-594) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-601) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-595) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-596) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-597) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370) · [nnom_local.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-598) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:589 (nnom: local_sumpool_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-589) · [LMX adapter: ml.lm2:4370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4370)


<a id="method-capi_fc4cd25a95722229"></a>
## `local_sumpool_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q7_CHW`](../ml.lm2#L5005):**

```lm2
ml\nnom\local_sumpool_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-279)

Source: [nnom_local.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-145) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-145) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-157) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-148) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-146) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-147) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-155) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-156) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-149) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-150) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-151) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-152) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-153) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-154) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:145 (nnom: local_sumpool_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-145) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)


<a id="method-capi_b060a1ac8c5c4e8b"></a>
## `local_sumpool_q7_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `padding_x` | `const: uint16_t` | padding sizes |
| `padding_y` | `const: uint16_t` | padding sizes |
| `stride_x` | `const: uint16_t` | stride |
| `stride_y` | `const: uint16_t` | stride |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, size = 4*output_size |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_sumpool_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t padding_x , const uint16_t padding_y , const uint16_t stride_x , const uint16_t stride_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_sumpool_q7_HWC`](../ml.lm2#L5024):**

```lm2
ml\nnom\local_sumpool_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_padding_x input_padding_y input_stride_x input_stride_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-206)

Source: [nnom_local.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-130) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-130) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-142) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-133) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-131) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-132) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-140) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-141) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-134) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-135) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-136) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-137) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-138) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935) · [nnom_local.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-139) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:130 (nnom: local_sumpool_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-130) · [LMX adapter: ml.lm2:4935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4935)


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

**Call shape [`local_tanh_q15`](../ml.lm2#L5712):**

```lm2
ml\nnom\local_tanh_q15(input_data input_size input_int_width)
```

**C implementation:** [nnom_local_q15.c:1475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-1475)

Source: [nnom_local.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-896) · [LMX adapter: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5697)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:896 (nnom: local_tanh_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-896) · [LMX adapter: ml.lm2:5697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5697)


<a id="method-capi_06fc2f1eed57e910"></a>
## `local_tanh_q7`

tanh

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@q7_t` | Activation vector transformed in place. † |
| `size` | `uint32_t` | Number of fixed-point elements to process. † |
| `int_width` | `int16_t` | Integer-bit width of the activation input used to scale the lookup-table index. † |

```c
void local_tanh_q7 ( q7_t * data , uint32_t size , int16_t int_width )
```

**Native result:** `void`.

**Call shape [`local_tanh_q7`](../ml.lm2#L5876):**

```lm2
ml\nnom\local_tanh_q7(input_data input_size input_int_width)
```

**C implementation:** [nnom_local.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-1456)

Source: [nnom_local.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-396) · [LMX adapter: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5859) · [nnom_local.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-397) · [LMX adapter: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5859)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:397 (nnom: local_tanh_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-397) · [LMX adapter: ml.lm2:5859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5859)


<a id="method-capi_5175b80c9264e0ba"></a>
## `local_up_sampling_q15_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q15_CHW ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q15_CHW`](../ml.lm2#L4491):**

```lm2
ml\nnom\local_up_sampling_q15_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-386)

Source: [nnom_local.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-632) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-632) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-640) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-635) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-633) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-634) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-638) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-639) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-636) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-637) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:632 (nnom: local_up_sampling_q15_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-632) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468)


<a id="method-capi_cf06dbd33f931166"></a>
## `local_up_sampling_q15_HWC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q15_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q15_HWC ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q15_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q15_HWC`](../ml.lm2#L4506):**

```lm2
ml\nnom\local_up_sampling_q15_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local_q15.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-354)

Source: [nnom_local.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-621) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-621) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-629) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-624) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-622) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-623) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-627) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-628) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-625) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468) · [nnom_local.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-626) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:621 (nnom: local_up_sampling_q15_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-621) · [LMX adapter: ml.lm2:4468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4468)


<a id="method-capi_b8aac59256ded00d"></a>
## `local_up_sampling_q7_CHW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q7_CHW ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q7_CHW`](../ml.lm2#L5052):**

```lm2
ml\nnom\local_up_sampling_q7_CHW(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

**C implementation:** [nnom_local.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-387)

Source: [nnom_local.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-172) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-172) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-395) · [nnom_local.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-175) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-173) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-174) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-178) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-179) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-176) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-177) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:172 (nnom: local_up_sampling_q7_CHW)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-172) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029)


<a id="method-capi_681bd15372495969"></a>
## `local_up_sampling_q7_HWC`

customised up sample pooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimension x or W |
| `dim_im_in_y` | `const: uint16_t` | input image dimension y or H |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `dim_kernel_x` | `const: uint16_t` | window kernel size |
| `dim_kernel_y` | `const: uint16_t` | window kernel size |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x or W |
| `dim_im_out_y` | `const: uint16_t` | output image dimension y or H |
| `bufferA` | `@q7_t` | a buffer for local storage, NULL by now |
| `Im_out` | `@q7_t` | Destination for the pooled or upsampled quantized feature map in the function's CHW/HWC layout. † |

```c
void local_up_sampling_q7_HWC ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t dim_kernel_x , const uint16_t dim_kernel_y , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y , q7_t * bufferA , q7_t * Im_out )
```

**Native result:** `void`.

**Call shape [`local_up_sampling_q7_HWC`](../ml.lm2#L5068):**

```lm2
ml\nnom\local_up_sampling_q7_HWC(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_dim_kernel_x input_dim_kernel_y input_dim_im_out_x input_dim_im_out_y input_bufferA input_Im_out)
```

<a id="worked-capi_681bd15372495969"></a>
**LMX example · `local_up_sampling_q7_HWC`**

Count calls to `local_up_sampling_q7_HWC` while processing the next item.

```lm2
if: hasItem
    ml\nnom\local_up_sampling_q7_HWC(Im_in dim_im_in_x dim_im_in_y ch_im_in dim_kernel_x dim_kernel_y dim_im_out_x dim_im_out_y bufferA Im_out)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [nnom_local.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-355)

Source: [nnom_local.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-160) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-161) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-161) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-363) · [nnom_local.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-164) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-162) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-163) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-167) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-168) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-165) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029) · [nnom_local.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-166) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:161 (nnom: local_up_sampling_q7_HWC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-161) · [LMX adapter: ml.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5029)


<a id="method-capi_e5f9854b4ca84c6a"></a>
## `local_zero_padding_CHW_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_CHW_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_CHW_q15`](../ml.lm2#L4620):**

```lm2
ml\nnom\local_zero_padding_CHW_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local_q15.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-909)

Source: [nnom_local.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-776) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-776) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-784) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-779) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-777) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-778) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-785) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-781) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-782) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-783) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-780) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:776 (nnom: local_zero_padding_CHW_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-776) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)


<a id="method-capi_4c50973bce36f336"></a>
## `local_zero_padding_CHW_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_CHW_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_CHW_q7`](../ml.lm2#L5127):**

```lm2
ml\nnom\local_zero_padding_CHW_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-908)

Source: [nnom_local.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-317) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-317) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-325) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-320) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-318) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-319) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-326) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-322) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-323) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-324) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-321) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:317 (nnom: local_zero_padding_CHW_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-317) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)


<a id="method-capi_443afb356b10bdfc"></a>
## `local_zero_padding_HWC_q15`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q15_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q15_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_HWC_q15 ( const q15_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q15_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_HWC_q15`](../ml.lm2#L4635):**

```lm2
ml\nnom\local_zero_padding_HWC_q15(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local_q15.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local_q15.c&lang=en#line-869)

Source: [nnom_local.h:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-764) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-764) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-772) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-767) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-765) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-766) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-773) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-769) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-770) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-771) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566) · [nnom_local.h:768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-768) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:764 (nnom: local_zero_padding_HWC_q15)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-764) · [LMX adapter: ml.lm2:4566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4566)


<a id="method-capi_630f6b16dab37e85"></a>
## `local_zero_padding_HWC_q7`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `Im_in` | `const: @q7_t` | input image |
| `dim_im_in_x` | `const: uint16_t` | input image dimention x |
| `dim_im_in_y` | `const: uint16_t` | input image dimention y |
| `ch_im_in` | `const: uint16_t` | number of input image channels |
| `padding_top` | `const: uint16_t` | padding sizes y |
| `padding_bottom` | `const: uint16_t` | padding sizes y |
| `padding_left` | `const: uint16_t` | padding sizes x |
| `padding_right` | `const: uint16_t` | padding sizes x |
| `Im_out` | `@q7_t` | output image |
| `dim_im_out_x` | `const: uint16_t` | output image dimension x |
| `dim_im_out_y` | `const: uint16_t` | Height of the output feature map after cropping or zero padding. † |

```c
void local_zero_padding_HWC_q7 ( const q7_t * Im_in , const uint16_t dim_im_in_x , const uint16_t dim_im_in_y , const uint16_t ch_im_in , const uint16_t padding_top , const uint16_t padding_bottom , const uint16_t padding_left , const uint16_t padding_right , q7_t * Im_out , const uint16_t dim_im_out_x , const uint16_t dim_im_out_y )
```

**Native result:** `void`.

**Call shape [`local_zero_padding_HWC_q7`](../ml.lm2#L5142):**

```lm2
ml\nnom\local_zero_padding_HWC_q7(input_Im_in input_dim_im_in_x input_dim_im_in_y input_ch_im_in input_padding_top input_padding_bottom input_padding_left input_padding_right input_Im_out input_dim_im_out_x input_dim_im_out_y)
```

**C implementation:** [nnom_local.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fbackends%2Fnnom_local.c&lang=en#line-868)

Source: [nnom_local.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-305) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-305) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-313) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-308) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-306) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-307) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-314) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-310) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-311) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-312) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073) · [nnom_local.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-309) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom_local.h:305 (nnom: local_zero_padding_HWC_q7)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_local.h&lang=en#line-305) · [LMX adapter: ml.lm2:5073](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5073)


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

**Call shape [`lstm_cell_free`](../ml.lm2#L7157):**

```lm2
ml\nnom\lstm_cell_free(input_cell)
```

**C implementation:** [nnom_lstm_cell.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-57)

Source: [nnom_lstm_cell.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-56) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bce640b5ca2ea43a"></a>
## `lstm_cell_q7_q15_build`

the state buffer and computational buffer shape of the cell

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_q7_q15_build ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`lstm_cell_q7_q15_build`](../ml.lm2#L7163):**

```lm2
ml\nnom\lstm_cell_q7_q15_build(input_cell)
```

**C implementation:** [nnom_lstm_cell.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-87)

Source: [nnom_lstm_cell.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-86) · [nnom_lstm_cell.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-57) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_44b0f0afab157e7f"></a>
## `lstm_cell_q7_q15_run`

Q7 input output Q7 weights Q15 states and intermediate buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t lstm_cell_q7_q15_run ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`lstm_cell_q7_q15_run`](../ml.lm2#L7169):**

```lm2
ml\nnom\lstm_cell_q7_q15_run(input_cell)
```

**C implementation — source variants:** [nnom_lstm_cell.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-121) · [nnom_lstm_cell.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-230)

Source: [nnom_lstm_cell.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-118) · [nnom_lstm_cell.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-58) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_235e70255d7117bf"></a>
## `lstm_cell_s`

LSTM

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_lstm_cell_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * lstm_cell_s ( const nnom_lstm_cell_config_t * config )
```

**Native result:** `nnom_rnn_cell_t *`.

**Call shape [`lstm_cell_s`](../ml.lm2#L6622):**

```lm2
ml\nnom\lstm_cell_s(input_config)
```

<details>
<summary>Details from the library documentation</summary>

LSTM RNN
unit = output shape
type of activation

</details>

**C implementation:** [nnom_lstm_cell.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-30)

Source: [nnom_lstm_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_lstm_cell.c&lang=en#line-27) · [nnom_lstm_cell.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-53) · [LMX adapter: ml.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6615) · [nnom_lstm_cell.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_lstm_cell.h&lang=en#line-54) · [LMX adapter: ml.lm2:6615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6615)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Long short-term memory](https://en.wikipedia.org/wiki/Long_short-term_memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a220b2beb5d5ba6c"></a>
## `maxpool_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t maxpool_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`maxpool_build`](../ml.lm2#L6948):**

```lm2
ml\nnom\maxpool_build(input_layer)
```

**C implementation:** [nnom_maxpool.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-101)

Source: [nnom_maxpool.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-51) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_maxpool.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-52) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`maxpool_run`](../ml.lm2#L6953):**

```lm2
ml\nnom\maxpool_run(input_layer)
```

**C implementation:** [nnom_maxpool.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-134)

Source: [nnom_maxpool.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-53) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_0b65c94c7823725a"></a>
## `maxpool_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * maxpool_s ( const nnom_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`maxpool_s`](../ml.lm2#L6660):**

```lm2
ml\nnom\maxpool_s(input_config)
```

**C implementation:** [nnom_maxpool.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_maxpool.c&lang=en#line-27)

Source: [nnom_maxpool.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-55) · [LMX adapter: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6648) · [nnom_maxpool.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_maxpool.h&lang=en#line-56) · [LMX adapter: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6648)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6f9957fd5ab7ac5b"></a>
## `model_compile`

compile as functional model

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

**Native result:** `nnom_status_t`.

**Call shape [`model_compile`](../ml.lm2#L5445):**

```lm2
ml\nnom\model_compile(input_m input_input input_output)
```

<details>
<summary>Details from the library documentation</summary>

a compiler can be use for both sequencial / functional model.
the output layer is optional only when the model is single output model
in this case, if output = NULL, the compile can find it by its own.

</details>

**C implementation:** [nnom.c:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-923)

Source: [nnom.c:920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-920) · [nnom.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-395) · [LMX adapter: ml.lm2:5435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5435) · [nnom.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-396) · [LMX adapter: ml.lm2:5435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5435)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:396 (nnom: model_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-396) · [LMX adapter: ml.lm2:5435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5435)


<a id="method-capi_4189e7286b35f95d"></a>
## `model_delete`

delete model.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

```c
void model_delete ( nnom_model_t * m )
```

**Native result:** `void`.

**Call shape [`model_delete`](../ml.lm2#L7076):**

```lm2
ml\nnom\model_delete(input_m)
```

**C implementation:** [nnom.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-374)

Source: [nnom.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-399) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071) · [nnom.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-400) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:400 (nnom: model_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-400) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071)


<a id="method-capi_1c37a8f442aa98db"></a>
## `model_delete_callback`

delete callback.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

```c
void model_delete_callback ( nnom_model_t * m )
```

**Native result:** `void`.

**Call shape [`model_delete_callback`](../ml.lm2#L7082):**

```lm2
ml\nnom\model_delete_callback(input_m)
```

**C implementation:** [nnom.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1086)

Source: [nnom.c:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1085) · [nnom.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-408) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071) · [nnom.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-409) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:409 (nnom: model_delete_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-409) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071)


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

**Call shape [`model_io_format`](../ml.lm2#L7087):**

```lm2
ml\nnom\model_io_format(input_m)
```

**C implementation:** [nnom_utils.c:376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-376)

Source: [nnom_utils.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-85) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_bfc2dba0cdc0c6c2"></a>
## `model_run`

run a prediction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t model_run ( nnom_model_t * m )
```

**Native result:** `nnom_status_t`.

**Call shape [`model_run`](../ml.lm2#L7061):**

```lm2
ml\nnom\model_run(input_m)
```

<details>
<summary>Details from the library documentation</summary>

run all layers.

</details>

**C implementation:** [nnom.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1070)

Source: [nnom.c:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1069) · [nnom.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-397) · [LMX adapter: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7055) · [nnom.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-398) · [LMX adapter: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7055)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:398 (nnom: model_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-398) · [LMX adapter: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7055)


<a id="method-capi_cfe9fa3a0141f2d4"></a>
## `model_set_callback`

callback, called after each layer has finished the calculation. this callback must return NN_SUCCESS for continually run the model. otherwise, model will be returned with the ERROR code. this function return NN_LENGTH_ERROR if the callback is already set to other.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |
| `layer_callback` | `model_set_callback_layer_callback_callback` | Callback invoked with the model and current layer during model execution. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t model_set_callback ( nnom_model_t * m , nnom_status_t ( * layer_callback ) ( nnom_model_t * m , nnom_layer_t * layer ) )
```

**Native result:** `nnom_status_t`.

**Call shape [`model_set_callback`](../ml.lm2#L5411):**

```lm2
ml\nnom\model_set_callback(input_m input_layer_callback)
```

<details>
<summary>Details from the library documentation</summary>

callback, called after each layer has finished the calculation.

</details>

**C implementation:** [nnom.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1076)

Source: [nnom.c:1075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-1075) · [nnom.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-404) · [LMX adapter: ml.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5400) · [nnom.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-407) · [LMX adapter: ml.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5400)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:407 (nnom: model_set_callback)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-407) · [LMX adapter: ml.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5400)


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

**Call shape [`model_stat`](../ml.lm2#L7092):**

```lm2
ml\nnom\model_stat(input_m)
```

**C implementation:** [nnom_utils.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-338)

Source: [nnom_utils.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-83) · [LMX adapter: ml.lm2:7071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7071)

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

**Call shape [`mult_run`](../ml.lm2#L6958):**

```lm2
ml\nnom\mult_run(input_layer)
```

**C implementation:** [nnom_matrix.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-209)

Source: [nnom_matrix.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-49) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ed91d9abe44bc978"></a>
## `mult_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_matrix_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * mult_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`mult_s`](../ml.lm2#L6638):**

```lm2
ml\nnom\mult_s(input_config)
```

**C implementation:** [nnom_matrix.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-46)

Source: [nnom_matrix.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-54) · [LMX adapter: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6627)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_498bf0d217341b38"></a>
## `new_model`

Model APIs create or init a model

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

**LMX result type:** `@nnom_model_t`.

```c
nnom_model_t * new_model ( nnom_model_t * m )
```

**Native result:** `nnom_model_t *`.

**Call shape [`new_model`](../ml.lm2#L7051):**

```lm2
ml\nnom\new_model(input_m)
```

<details>
<summary>Details from the library documentation</summary>

when model=NULL, it create a new sequential model

</details>

**C implementation:** [nnom.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-271)

Source: [nnom.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-270) · [nnom.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-390) · [LMX adapter: ml.lm2:7045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7045) · [nnom.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-392) · [LMX adapter: ml.lm2:7045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7045)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:392 (nnom: new_model)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-392) · [LMX adapter: ml.lm2:7045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7045)


<a id="method-capi_a64702b7b31e4b9e"></a>
## `new_tensor`

initialise/create new tensor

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

**Native result:** `nnom_tensor_t *`.

**Call shape [`new_tensor`](../ml.lm2#L4339):**

```lm2
ml\nnom\new_tensor(input_type input_num_dim input_num_channel)
```

**C implementation:** [nnom_tensor.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-53)

Source: [nnom_tensor.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-52) · [nnom_tensor.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-25) · [LMX adapter: ml.lm2:4329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4329)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b0bda159d97e663a"></a>
## `nnom_alignto`

utils

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `size_t` | Size or offset rounded up to the requested alignment boundary. † |
| `alignment` | `uint32_t` | Alignment boundary used when rounding the value upward. † |

**LMX result type:** `size_t`.

```c
size_t nnom_alignto ( size_t value , uint32_t alignment )
```

**Native result:** `size_t`.

**Call shape [`nnom_alignto`](../ml.lm2#L5904):**

```lm2
ml\nnom\nnom_alignto(input_value input_alignment)
```

**C implementation:** [nnom.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-90)

Source: [nnom.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-379) · [LMX adapter: ml.lm2:5896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5896) · [nnom.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-380) · [LMX adapter: ml.lm2:5896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5896)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:380 (nnom: nnom_alignto)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-380) · [LMX adapter: ml.lm2:5896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5896)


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

**Call shape [`nnom_free`](../ml.lm2#L6474):**

```lm2
ml\nnom\nnom_free(input_p)
```

**C implementation:** [nnom.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-55)

Source: [nnom.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-337) · [LMX adapter: ml.lm2:6470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6470)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:337 (nnom: nnom_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-337) · [LMX adapter: ml.lm2:6470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6470)


<a id="method-capi_eccb218bda9e84a6"></a>
## `nnom_hook_length`

return the length of the hook lists

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hook` | `@nnom_layer_hook_t` | Linked layer-hook list whose connections are counted. † |

**LMX result type:** `size_t`.

```c
size_t nnom_hook_length ( nnom_layer_hook_t * hook )
```

**Native result:** `size_t`.

**Call shape [`nnom_hook_length`](../ml.lm2#L6770):**

```lm2
ml\nnom\nnom_hook_length(input_hook)
```

**C implementation:** [nnom.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-471)

Source: [nnom.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-470) · [nnom.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-382) · [LMX adapter: ml.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6764)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:382 (nnom: nnom_hook_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-382) · [LMX adapter: ml.lm2:6764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6764)


<a id="method-capi_7a49946b58b65c95"></a>
## `nnom_io_length`

return the length of the io lists

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `io` | `@nnom_layer_io_t` | Input/output connection chain used to append or count auxiliary connections. † |

**LMX result type:** `size_t`.

```c
size_t nnom_io_length ( nnom_layer_io_t * io )
```

**Native result:** `size_t`.

**Call shape [`nnom_io_length`](../ml.lm2#L6781):**

```lm2
ml\nnom\nnom_io_length(input_io)
```

<a id="worked-capi_7a49946b58b65c95"></a>
**LMX example · `nnom_io_length`**

Compare the result of `nnom_io_length` with a threshold of 16, including the boundary.

```lm2
size_t: measured := ml\nnom\nnom_io_length(io)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [nnom.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-457)

Source: [nnom.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-456) · [nnom.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-381) · [LMX adapter: ml.lm2:6775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6775)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:381 (nnom: nnom_io_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-381) · [LMX adapter: ml.lm2:6775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6775)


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

**Call shape [`nnom_malloc`](../ml.lm2#L7294):**

```lm2
ml\nnom\nnom_malloc(input_size)
```

**C implementation:** [nnom.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-36)

Source: [nnom.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-336) · [LMX adapter: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7289)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:336 (nnom: nnom_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-336) · [LMX adapter: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7289)


<a id="method-capi_3074294852097c20"></a>
## `nnom_mem`

memory (malloc + memeset 0)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `size_t` | Number of bytes requested or provided for the NNoM memory arena. † |

**LMX result type:** `@`.

```c
void * nnom_mem ( size_t size )
```

**Native result:** `void *`.

**Call shape [`nnom_mem`](../ml.lm2#L7300):**

```lm2
ml\nnom\nnom_mem(input_size)
```

**C implementation:** [nnom.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-58)

Source: [nnom.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-384) · [LMX adapter: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7289) · [nnom.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-385) · [LMX adapter: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7289)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:385 (nnom: nnom_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-385) · [LMX adapter: ml.lm2:7289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7289)


<a id="method-capi_efba9a4bb5a511cf"></a>
## `nnom_mem_stat`

get how much memory has been taken

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t nnom_mem_stat ( void )
```

**Native result:** `size_t`.

**Call shape [`nnom_mem_stat`](../ml.lm2#L6445):**

```lm2
ml\nnom\nnom_mem_stat()
```

**C implementation:** [nnom.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-70)

Source: [nnom.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-387) · [LMX adapter: ml.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6439) · [nnom.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-388) · [LMX adapter: ml.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6439)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:388 (nnom: nnom_mem_stat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-388) · [LMX adapter: ml.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6439)


<a id="method-capi_9bb8b97fe73956c4"></a>
## `nnom_predict`

-------------------------------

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

**Native result:** `nnom_status_t`.

**Call shape [`nnom_predict`](../ml.lm2#L5460):**

```lm2
ml\nnom\nnom_predict(input_m input_label input_prob)
```

<details>
<summary>Details from the library documentation</summary>

stand alone prediction API
this api test one set of data, return the prediction
return the predicted label
return NN_ARGUMENT_ERROR if parameter error

stand alone prediction API
this api test one set of data, return the prediction

</details>

**C implementation:** [nnom_utils.c:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-258)

Source: [nnom_utils.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-256) · [nnom_utils.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-75) · [LMX adapter: ml.lm2:5450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5450) · [nnom_utils.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-81) · [LMX adapter: ml.lm2:5450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5450)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_6f2c772ed5a15183"></a>
## `nnom_set_static_buf`

local static functions when libc is not available

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@` | Caller-provided memory arena used by the static allocator. † |
| `size` | `size_t` | Number of bytes requested or provided for the NNoM memory arena. † |

```c
void nnom_set_static_buf ( void * buf , size_t size )
```

**Native result:** `void`.

**Call shape [`nnom_set_static_buf`](../ml.lm2#L4365):**

```lm2
ml\nnom\nnom_set_static_buf(input_buf input_size)
```

**C implementation:** [nnom.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-30)

Source: [nnom.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-333) · [LMX adapter: ml.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4358) · [nnom.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-335) · [LMX adapter: ml.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4358)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:335 (nnom: nnom_set_static_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-335) · [LMX adapter: ml.lm2:4358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-4358)


<a id="method-capi_f75e4129521a3dce"></a>
## `output_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t output_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call form `output_build`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [nnom_output.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-31) · [LMX description: nnom_nnom.lmx:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-278) · [nnom_output.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-32) · [LMX description: nnom_nnom.lmx:278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-278)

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

**Call shape [`output_run`](../ml.lm2#L6963):**

```lm2
ml\nnom\output_run(input_layer)
```

**C implementation:** [nnom_output.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-51)

Source: [nnom_output.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-33) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ecbc3275ff6b24d8"></a>
## `output_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_io_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * output_s ( const nnom_io_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`output_s`](../ml.lm2#L6599):**

```lm2
ml\nnom\output_s(input_config)
```

**C implementation:** [nnom_output.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_output.c&lang=en#line-23)

Source: [nnom_output.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-35) · [LMX adapter: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6587) · [nnom_output.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_output.h&lang=en#line-36) · [LMX adapter: ml.lm2:6587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6587)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b25a2c00478f9bf8"></a>
## `prediction_create`

create a prediction input model, the buf pointer to the softwmax output (Temporary, this can be extract from model) the size of softmax output (the num of lable) the top k that wants to record.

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

**Native result:** `nnom_predict_t *`.

**Call shape [`prediction_create`](../ml.lm2#L5430):**

```lm2
ml\nnom\prediction_create(input_m input_buf_prediction input_label_num input_top_k_size)
```

**C implementation:** [nnom_utils.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-64)

Source: [nnom_utils.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-60) · [nnom_utils.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-47) · [LMX adapter: ml.lm2:5416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5416) · [nnom_utils.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-51) · [LMX adapter: ml.lm2:5416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5416)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_212adfbffe9e46c0"></a>
## `prediction_delete`

free all resources

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_delete ( nnom_predict_t * pre )
```

**Native result:** `void`.

**Call shape [`prediction_delete`](../ml.lm2#L7103):**

```lm2
ml\nnom\prediction_delete(input_pre)
```

**C implementation:** [nnom_utils.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-173)

Source: [nnom_utils.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-63) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097) · [nnom_utils.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-64) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3089477e869b9d37"></a>
## `prediction_end`

to mark prediction finished

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_end ( nnom_predict_t * pre )
```

**Native result:** `void`.

**Call shape [`prediction_end`](../ml.lm2#L7110):**

```lm2
ml\nnom\prediction_end(input_pre)
```

**C implementation:** [nnom_utils.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-166)

Source: [nnom_utils.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-60) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097) · [nnom_utils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-61) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_184b12dbf19edc84"></a>
## `prediction_matrix`

print matrix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_matrix ( nnom_predict_t * pre )
```

**Native result:** `void`.

**Call shape [`prediction_matrix`](../ml.lm2#L7117):**

```lm2
ml\nnom\prediction_matrix(input_pre)
```

**C implementation:** [nnom_utils.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-178)

Source: [nnom_utils.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-66) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097) · [nnom_utils.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-67) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9d79686e9c412ecd"></a>
## `prediction_run`

after a new data is set in input feed data to prediction input the current label, (range from 0 to total number of label -1) (the current input data should be set by user manully to the input buffer of the model.)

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

**Native result:** `nnom_status_t`.

**Call shape [`prediction_run`](../ml.lm2#L5479):**

```lm2
ml\nnom\prediction_run(input_pre input_true_label input_predict_label input_prob)
```

**C implementation:** [nnom_utils.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-88)

Source: [nnom_utils.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-84) · [nnom_utils.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-58) · [LMX adapter: ml.lm2:5465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5465)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_046bd9d5bc5d9112"></a>
## `prediction_summary`

this function is to print sumarry

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_summary ( nnom_predict_t * pre )
```

**Native result:** `void`.

**Call shape [`prediction_summary`](../ml.lm2#L7124):**

```lm2
ml\nnom\prediction_summary(input_pre)
```

**C implementation:** [nnom_utils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-227)

Source: [nnom_utils.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-226) · [nnom_utils.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-72) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097) · [nnom_utils.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-73) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab902d08ea3043b2"></a>
## `prediction_top_k`

print top-k

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pre` | `@nnom_predict_t` | Prediction-evaluation state containing model/output references, confusion matrix, top-k counts, and timing totals. † |

```c
void prediction_top_k ( nnom_predict_t * pre )
```

**Native result:** `void`.

**Call shape [`prediction_top_k`](../ml.lm2#L7131):**

```lm2
ml\nnom\prediction_top_k(input_pre)
```

<details>
<summary>Details from the library documentation</summary>

top-k

</details>

**C implementation:** [nnom_utils.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-209)

Source: [nnom_utils.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_utils.c&lang=en#line-208) · [nnom_utils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-69) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097) · [nnom_utils.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_utils.h&lang=en#line-70) · [LMX adapter: ml.lm2:7097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7097)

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

**Call shape [`reshape_build`](../ml.lm2#L6968):**

```lm2
ml\nnom\reshape_build(input_layer)
```

**C implementation:** [nnom_reshape.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-59)

Source: [nnom_reshape.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-46) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

Source: [nnom_reshape.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-47) · [LMX description: nnom_nnom.lmx:289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnnom_nnom.lmx&lang=en#line-289)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ee4259afcffc6d5c"></a>
## `reshape_run`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t reshape_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`reshape_run`](../ml.lm2#L6974):**

```lm2
ml\nnom\reshape_run(input_layer)
```

**C implementation:** [nnom_reshape.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-73)

Source: [nnom_reshape.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-44) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_reshape.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-45) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_be97084b8b6e6f7e"></a>
## `reshape_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_reshape_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * reshape_s ( const nnom_reshape_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`reshape_s`](../ml.lm2#L6678):**

```lm2
ml\nnom\reshape_s(input_config)
```

**C implementation:** [nnom_reshape.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_reshape.c&lang=en#line-23)

Source: [nnom_reshape.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-49) · [LMX adapter: ml.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6671) · [nnom_reshape.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_reshape.h&lang=en#line-50) · [LMX adapter: ml.lm2:6671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6671)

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

**Call shape [`rnn_build`](../ml.lm2#L6979):**

```lm2
ml\nnom\rnn_build(input_layer)
```

**C implementation:** [nnom_rnn.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-85)

Source: [nnom_rnn.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-78) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`rnn_free`](../ml.lm2#L6984):**

```lm2
ml\nnom\rnn_free(input_layer)
```

**C implementation:** [nnom_rnn.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-72)

Source: [nnom_rnn.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-79) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`rnn_run`](../ml.lm2#L6989):**

```lm2
ml\nnom\rnn_run(input_layer)
```

**C implementation:** [nnom_rnn.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-135)

Source: [nnom_rnn.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-77) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3f3e7ecf1eef7dd3"></a>
## `rnn_s`

rnn layer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |
| `config` | `const: @nnom_rnn_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * rnn_s ( nnom_rnn_cell_t * cell , const nnom_rnn_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`rnn_s`](../ml.lm2#L5492):**

```lm2
ml\nnom\rnn_s(input_cell input_config)
```

<details>
<summary>Details from the library documentation</summary>

RNN

</details>

**C implementation:** [nnom_rnn.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-27)

Source: [nnom_rnn.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_rnn.c&lang=en#line-26) · [nnom_rnn.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-74) · [LMX adapter: ml.lm2:5484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5484) · [nnom_rnn.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_rnn.h&lang=en#line-75) · [LMX adapter: ml.lm2:5484](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5484)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_faa7662c5e79e3f4"></a>
## `sequencial_compile`

compile as sequencial model

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@nnom_model_t` | Neural-network model and its execution state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sequencial_compile ( nnom_model_t * m )
```

**Native result:** `nnom_status_t`.

**Call shape [`sequencial_compile`](../ml.lm2#L7067):**

```lm2
ml\nnom\sequencial_compile(input_m)
```

<details>
<summary>Details from the library documentation</summary>

This is a simplified API for compile models with sequencial model only
this does not require specified Input / Output layers

</details>

**C implementation:** [nnom.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-999)

Source: [nnom.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom.c&lang=en#line-997) · [nnom.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-393) · [LMX adapter: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7055) · [nnom.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-394) · [LMX adapter: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7055)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: nnom.h:394 (nnom: sequencial_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom.h&lang=en#line-394) · [LMX adapter: ml.lm2:7055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7055)


<a id="method-capi_273b1942fcbf1f15"></a>
## `shape`

properties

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

**Native result:** `nnom_3d_shape_t`.

**Call shape [`shape`](../ml.lm2#L7285):**

```lm2
ml\nnom\shape(input_h input_w input_c)
```

<a id="worked-capi_273b1942fcbf1f15"></a>
**LMX example · `shape`**

Collect the inputs of `shape` in one method description.

```lm2
ReadShape:
    size_t: h
    size_t: w
    size_t: c
    return: ml\nnom\nnom_3d_shape_t
    run:
        return: ml\nnom\shape(h w c)
```

Calling `run` yields a `nnom_3d_shape_t` value that another method of the same input type can receive.

**C implementation:** [nnom_layers.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-28)

Source: [nnom_layers.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-27) · [LMX adapter: ml.lm2:7275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7275) · [nnom_layers.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-28) · [LMX adapter: ml.lm2:7275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7275)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_dc6db9b05e593795"></a>
## `shape_size`

nnom_qformat_t qformat(int8_t m, int8_t n);

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@nnom_3d_shape_t` | Three-dimensional tensor shape. † |

**LMX result type:** `size_t`.

```c
size_t shape_size ( nnom_3d_shape_t * s )
```

**Native result:** `size_t`.

**Call shape [`shape_size`](../ml.lm2#L6737):**

```lm2
ml\nnom\shape_size(input_s)
```

**C implementation:** [nnom_layers.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-21)

Source: [nnom_layers.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-33) · [LMX adapter: ml.lm2:6731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6731) · [nnom_layers.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-34) · [LMX adapter: ml.lm2:6731](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6731)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7fcc9a41c9868f98"></a>
## `simple_cell_build`

the state buffer and computational buffer shape of the cell

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t simple_cell_build ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`simple_cell_build`](../ml.lm2#L7175):**

```lm2
ml\nnom\simple_cell_build(input_cell)
```

**C implementation:** [nnom_simple_cell.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-63)

Source: [nnom_simple_cell.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-62) · [nnom_simple_cell.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-78) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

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

**Call shape [`simple_cell_free`](../ml.lm2#L7180):**

```lm2
ml\nnom\simple_cell_free(input_cell)
```

**C implementation:** [nnom_simple_cell.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-57)

Source: [nnom_simple_cell.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-77) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_dc6075cbe9470eea"></a>
## `simple_cell_run`

def call(self, inputs, states, training=None): prev_output = states[0] if nest.is_sequence(states) else states

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cell` | `@nnom_rnn_cell_t` | Recurrent neural-network cell and its recurrent state. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t simple_cell_run ( nnom_rnn_cell_t * cell )
```

**Native result:** `nnom_status_t`.

**Call shape [`simple_cell_run`](../ml.lm2#L7186):**

```lm2
ml\nnom\simple_cell_run(input_cell)
```

<details>
<summary>Details from the library documentation</summary>

h = K.dot(inputs, self.kernel)
h = K.bias_add(h, self.bias)

h2 = K.dot(prev_output, self.recurrent_kernel)
output = h + H2
output = self.activation(output)

new_state = [output] if nest.is_sequence(states) else output
return output, new_state

</details>

**C implementation:** [nnom_simple_cell.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-115)

Source: [nnom_simple_cell.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-100) · [nnom_simple_cell.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-79) · [LMX adapter: ml.lm2:7136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7136)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a159e879889e6ce9"></a>
## `simple_cell_s`

RNN cells The shape for RNN input is (batch, timestamp, feature), where batch is always 1.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_simple_cell_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_rnn_cell_t`.

```c
nnom_rnn_cell_t * simple_cell_s ( const nnom_simple_cell_config_t * config )
```

**Native result:** `nnom_rnn_cell_t *`.

**Call shape [`simple_cell_s`](../ml.lm2#L6690):**

```lm2
ml\nnom\simple_cell_s(input_config)
```

<details>
<summary>Details from the library documentation</summary>

SimpleCell

Simple RNN
unit = output shape
type of activation

</details>

**C implementation:** [nnom_simple_cell.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-30)

Source: [nnom_simple_cell.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_simple_cell.c&lang=en#line-27) · [nnom_simple_cell.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-71) · [LMX adapter: ml.lm2:6683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6683) · [nnom_simple_cell.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_simple_cell.h&lang=en#line-75) · [LMX adapter: ml.lm2:6683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6683)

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

**Call shape [`softmax_build`](../ml.lm2#L6994):**

```lm2
ml\nnom\softmax_build(input_layer)
```

**C implementation:** [nnom_softmax.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-64)

Source: [nnom_softmax.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-37) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a726d091757f257c"></a>
## `softmax_run`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t softmax_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`softmax_run`](../ml.lm2#L7000):**

```lm2
ml\nnom\softmax_run(input_layer)
```

**C implementation:** [nnom_softmax.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-76)

Source: [nnom_softmax.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-35) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_softmax.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-36) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_894971cd637f7729"></a>
## `softmax_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_softmax_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * softmax_s ( const nnom_softmax_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`softmax_s`](../ml.lm2#L6702):**

```lm2
ml\nnom\softmax_s(input_config)
```

<a id="worked-capi_894971cd637f7729"></a>
**LMX example · `softmax_s`**

Save the address returned by `softmax_s` and check it before accessing the data.

```lm2
@ml\nnom\nnom_layer_t: address := ml\nnom\softmax_s(config)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [nnom_softmax.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_softmax.c&lang=en#line-27)

Source: [nnom_softmax.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-39) · [LMX adapter: ml.lm2:6695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6695) · [nnom_softmax.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_softmax.h&lang=en#line-40) · [LMX adapter: ml.lm2:6695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6695)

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

**Call shape [`stride`](../ml.lm2#L7271):**

```lm2
ml\nnom\stride(input_h input_w)
```

<a id="worked-capi_6eac59a1f4032499"></a>
**LMX example · `stride`**

Collect the inputs of `stride` in one method description.

```lm2
ReadStride:
    size_t: h
    size_t: w
    return: ml\nnom\nnom_3d_shape_t
    run:
        return: ml\nnom\stride(h w)
```

Calling `run` yields a `nnom_3d_shape_t` value that another method of the same input type can receive.

**C implementation:** [nnom_layers.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_layers.c&lang=en#line-40)

Source: [nnom_layers.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_layers.h&lang=en#line-30) · [LMX adapter: ml.lm2:7252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7252)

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

**Call shape [`sub_run`](../ml.lm2#L7005):**

```lm2
ml\nnom\sub_run(input_layer)
```

**C implementation:** [nnom_matrix.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-177)

Source: [nnom_matrix.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-48) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_a134d4333d7a7cac"></a>
## `sub_s`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_matrix_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * sub_s ( const nnom_matrix_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`sub_s`](../ml.lm2#L6643):**

```lm2
ml\nnom\sub_s(input_config)
```

**C implementation:** [nnom_matrix.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_matrix.c&lang=en#line-38)

Source: [nnom_matrix.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_matrix.h&lang=en#line-53) · [LMX adapter: ml.lm2:6627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6627)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d48fceb1a8b718ef"></a>
## `sumpool_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sumpool_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`sumpool_build`](../ml.lm2#L7011):**

```lm2
ml\nnom\sumpool_build(input_layer)
```

**C implementation:** [nnom_sumpool.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-60)

Source: [nnom_sumpool.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-34) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_sumpool.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-35) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_fdc32026d48dbc88"></a>
## `sumpool_run`

sum pooling, dynamic change Q format, must be used in the last layer before softmax in current version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t sumpool_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`sumpool_run`](../ml.lm2#L7017):**

```lm2
ml\nnom\sumpool_run(input_layer)
```

**C implementation:** [nnom_sumpool.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-73)

Source: [nnom_sumpool.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-72) · [nnom_sumpool.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-36) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_9ef586fe6bf43d25"></a>
## `sumpool_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_pool_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * sumpool_s ( const nnom_pool_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`sumpool_s`](../ml.lm2#L6666):**

```lm2
ml\nnom\sumpool_s(input_config)
```

**C implementation:** [nnom_sumpool.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_sumpool.c&lang=en#line-22)

Source: [nnom_sumpool.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-38) · [LMX adapter: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6648) · [nnom_sumpool.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_sumpool.h&lang=en#line-39) · [LMX adapter: ml.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6648)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_ab0516d24f265c71"></a>
## `tensor_chw2hwc_q7`

change format from CHW to HWC the shape of the data, input data, output data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `des` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `src` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

```c
void tensor_chw2hwc_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

**Native result:** `void`.

**Call shape [`tensor_chw2hwc_q7`](../ml.lm2#L7212):**

```lm2
ml\nnom\tensor_chw2hwc_q7(input_des input_src)
```

<details>
<summary>Details from the library documentation</summary>

only support 3d tensor
change format from CHW to HWC

</details>

**C implementation:** [nnom_tensor.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-183)

Source: [nnom_tensor.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-181) · [nnom_tensor.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-42) · [LMX adapter: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7205) · [nnom_tensor.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-44) · [LMX adapter: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7205)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_b0639746a6f726cf"></a>
## `tensor_cpy_attr`

this method copy the attributes of a tensor to a new tensor before that, src and des tensor must already have QTYPE and NUM_OF_DIM set. Note, the tensors must have the same lenght. this method wont cpy the memory pointer data (we will assign memory later after building)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `des` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `src` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `@nnom_tensor_t`.

```c
nnom_tensor_t * tensor_cpy_attr ( nnom_tensor_t * des , nnom_tensor_t * src )
```

**Native result:** `nnom_tensor_t *`.

**Call shape [`tensor_cpy_attr`](../ml.lm2#L7201):**

```lm2
ml\nnom\tensor_cpy_attr(input_des input_src)
```

**C implementation:** [nnom_tensor.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-137)

Source: [nnom_tensor.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-134) · [nnom_tensor.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-32) · [LMX adapter: ml.lm2:7191](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7191)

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

**Call shape [`tensor_get_num_channel`](../ml.lm2#L7228):**

```lm2
ml\nnom\tensor_get_num_channel(input_t)
```

**C implementation:** [nnom_tensor.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-39)

Source: [nnom_tensor.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-33) · [LMX adapter: ml.lm2:7223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7223)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_3c3cc09a99052b75"></a>
## `tensor_hwc2chw_q7`

only support 3d tensor change format from CHW to HWC the shape of the data, input data, output data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `des` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |
| `src` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

```c
void tensor_hwc2chw_q7 ( nnom_tensor_t * des , nnom_tensor_t * src )
```

**Native result:** `void`.

**Call shape [`tensor_hwc2chw_q7`](../ml.lm2#L7219):**

```lm2
ml\nnom\tensor_hwc2chw_q7(input_des input_src)
```

<details>
<summary>Details from the library documentation</summary>

change format from CHW to HWC
the shape of the data, input data, output data

</details>

**C implementation:** [nnom_tensor.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-162)

Source: [nnom_tensor.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-160) · [nnom_tensor.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-37) · [LMX adapter: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7205) · [nnom_tensor.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-40) · [LMX adapter: ml.lm2:7205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7205)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_4038f098f9a3f9d1"></a>
## `tensor_set_attr`

set tensor by pointer for tensor with quantized type NNOM_QTYPE_PER_AXIS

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

**Native result:** `nnom_tensor_t *`.

**Call shape [`tensor_set_attr`](../ml.lm2#L5534):**

```lm2
ml\nnom\tensor_set_attr(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
```

**C implementation:** [nnom_tensor.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-111)

Source: [nnom_tensor.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-109) · [nnom_tensor.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-30) · [LMX adapter: ml.lm2:5518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5518)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_de13283095be87dd"></a>
## `tensor_set_attr_v`

set tensor by value for tensor with quantized type NNOM_QTYPE_PER_TENSOR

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

**Native result:** `nnom_tensor_t *`.

**Call shape [`tensor_set_attr_v`](../ml.lm2#L5513):**

```lm2
ml\nnom\tensor_set_attr_v(input_t input_dec_bit input_offset input_dim input_num_dim input_bitwidth)
```

**C implementation:** [nnom_tensor.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-93)

Source: [nnom_tensor.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-91) · [nnom_tensor.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-26) · [LMX adapter: ml.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5497) · [nnom_tensor.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-28) · [LMX adapter: ml.lm2:5497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-5497)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_5cf3220627d37216"></a>
## `tensor_size`

tensor size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@nnom_tensor_t` | Neural-network tensor with shape and data representation. † |

**LMX result type:** `size_t`.

```c
size_t tensor_size ( nnom_tensor_t * t )
```

**Native result:** `size_t`.

**Call shape [`tensor_size`](../ml.lm2#L7234):**

```lm2
ml\nnom\tensor_size(input_t)
```

<a id="worked-capi_5cf3220627d37216"></a>
**LMX example · `tensor_size`**

Compare the result of `tensor_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := ml\nnom\tensor_size(t)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [nnom_tensor.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-22)

Source: [nnom_tensor.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-21) · [nnom_tensor.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-34) · [LMX adapter: ml.lm2:7223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7223)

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

**Call shape [`tensor_size_byte`](../ml.lm2#L7239):**

```lm2
ml\nnom\tensor_size_byte(input_t)
```

**C implementation:** [nnom_tensor.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Fcore%2Fnnom_tensor.c&lang=en#line-33)

Source: [nnom_tensor.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Fnnom_tensor.h&lang=en#line-35) · [LMX adapter: ml.lm2:7223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-7223)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_1046bf3cd132517e"></a>
## `upsample_build`

Methods

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t upsample_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`upsample_build`](../ml.lm2#L7023):**

```lm2
ml\nnom\upsample_build(input_layer)
```

**C implementation:** [nnom_upsample.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-64)

Source: [nnom_upsample.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-46) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_upsample.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-47) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_43c8894fda28ba9b"></a>
## `upsample_run`

up sampling, or so called unpooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t upsample_run ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`upsample_run`](../ml.lm2#L7029):**

```lm2
ml\nnom\upsample_run(input_layer)
```

**C implementation:** [nnom_upsample.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-88)

Source: [nnom_upsample.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-87) · [nnom_upsample.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-48) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_c07555b84e2f3e15"></a>
## `upsample_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_upsample_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * upsample_s ( const nnom_upsample_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`upsample_s`](../ml.lm2#L6714):**

```lm2
ml\nnom\upsample_s(input_config)
```

**C implementation:** [nnom_upsample.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_upsample.c&lang=en#line-22)

Source: [nnom_upsample.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-42) · [LMX adapter: ml.lm2:6707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6707) · [nnom_upsample.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_upsample.h&lang=en#line-43) · [LMX adapter: ml.lm2:6707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6707)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_d461d5fe332ab85e"></a>
## `zero_padding_build`

method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `layer` | `@nnom_layer_t` | Neural-network layer and its tensor connections. † |

**LMX result type:** `nnom_status_t`.

```c
nnom_status_t zero_padding_build ( nnom_layer_t * layer )
```

**Native result:** `nnom_status_t`.

**Call shape [`zero_padding_build`](../ml.lm2#L7035):**

```lm2
ml\nnom\zero_padding_build(input_layer)
```

**C implementation:** [nnom_zero_padding.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-64)

Source: [nnom_zero_padding.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-46) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797) · [nnom_zero_padding.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-47) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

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

**Call shape [`zero_padding_run`](../ml.lm2#L7040):**

```lm2
ml\nnom\zero_padding_run(input_layer)
```

**C implementation:** [nnom_zero_padding.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-87)

Source: [nnom_zero_padding.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-48) · [LMX adapter: ml.lm2:6797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6797)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)


<a id="method-capi_7f33310a0587c26f"></a>
## `zeropadding_s`

API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @nnom_zero_padding_config_t` | Prepared neural-network layer configuration supplied to this operation. † |

**LMX result type:** `@nnom_layer_t`.

```c
nnom_layer_t * zeropadding_s ( const nnom_zero_padding_config_t * config )
```

**Native result:** `nnom_layer_t *`.

**Call shape [`zeropadding_s`](../ml.lm2#L6726):**

```lm2
ml\nnom\zeropadding_s(input_config)
```

**C implementation:** [nnom_zero_padding.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Fsrc%2Flayers%2Fnnom_zero_padding.c&lang=en#line-22)

Source: [nnom_zero_padding.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-42) · [LMX adapter: ml.lm2:6719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6719) · [nnom_zero_padding.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnnom%2Finc%2Flayers%2Fnnom_zero_padding.h&lang=en#line-43) · [LMX adapter: ml.lm2:6719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-6719)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: nnom](https://github.com/majianjia/nnom)
