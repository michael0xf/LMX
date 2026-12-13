# tensors:mint — method reference

Pinned source version: `pinned upstream snapshot 2025-07-19`. License: NOASSERTION.

<a id="example"></a>
## LMX example · `mt_tensor_count_element`

A CPU tensor has dimensions 2 × 3 × 4. Count its elements for a linear traversal.

```lm2
TensorElements:
    @tensor\mint\mt_tensor: samples
    return: int
    run:
        return: tensor\mint\mt_tensor_count_element(samples)
```

There are 24 elements, with linear indices 0 through 23.

[`mt_tensor_count_element`](#method-capi_8ec8ab463f0558b0)

## Practical examples

- [A Mint matrix product](#scenario-more_science_mint_matrix_product)

## Function examples

[`mt_exp`](#worked-capi_4587ad6c4485d03e) · [`mt_image_resize`](#worked-capi_790bfbde82b171bc) · [`mt_layer_kind_to_string`](#worked-capi_6d1b16293d2ef2f6) · [`mt_matmul`](#worked-capi_0a4443a4477ca02f)

[`mt_max`](#worked-capi_e14346718031e20b) · [`mt_relu_inplace`](#worked-capi_2fee9d9ad6b51807) · [`mt_tensor_free`](#worked-capi_71ba831c07f927f5) · [`mt_tensor_load_image`](#worked-capi_2e17e0f214a978b2)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e7e7b4bb34eabf47"></a>
## `mt_adaptive_avg_pool_2d`

Adaptive version of average pooling. This typically allows the use of any arbitrary input size to obtain consistent size for the intermediate layer representation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `out_h` | `int` | Desired output height in spatial elements. † |
| `out_w` | `int` | Desired output width in spatial elements. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_adaptive_avg_pool_2d ( mt_tensor * x , int out_h , int out_w )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_adaptive_avg_pool_2d`](../tensor.lm2#L318):**

```lm2
tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
```

**Implementation in header:** [mint.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-765) · [LMX adapter: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302)

Source: [mint.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-216) · [LMX adapter: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302) · [mint.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-219) · [LMX adapter: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302) · [mint.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-765) · [LMX adapter: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:219 (mint: mt_adaptive_avg_pool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-219) · [LMX adapter: tensor.lm2:302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-302)


<a id="method-capi_fc09cdc183d52517"></a>
## `mt_add`

Element-wise addition

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_add`](../tensor.lm2#L731):**

```lm2
tensor\mint\mt_add(input_a input_b)
```

**Implementation in header:** [mint.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1233) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

Source: [mint.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-220) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-221) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1233) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:221 (mint: mt_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-221) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)


<a id="method-capi_f23a2c432d8b3834"></a>
## `mt_affine`

Affine transformation, i.e., matmul(x, w) + b. Tensor b needs to have one dimension with length of matmul result's trailing dimension. The addition operation will broadcast b along matmul(x, w)'s first dimension.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `w` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_affine ( mt_tensor * x , mt_tensor * w , mt_tensor * b )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_affine`](../tensor.lm2#L913):**

```lm2
tensor\mint\mt_affine(input_x input_w input_b)
```

**Implementation in header:** [mint.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1249) · [LMX adapter: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897)

Source: [mint.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-222) · [LMX adapter: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897) · [mint.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-225) · [LMX adapter: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897) · [mint.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1249) · [LMX adapter: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:225 (mint: mt_affine)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-225) · [LMX adapter: tensor.lm2:897](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-897)


<a id="method-capi_8766bad795ecbff4"></a>
## `mt_avg_pool_2d`

Average pooling

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `kernel_size` | `int` | Side length of the square averaging window. † |
| `stride` | `int` | Spatial step between neighboring pooling or convolution windows. † |
| `pad` | `@int` | Spatial padding extents applied around the input before pooling or convolution. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_avg_pool_2d ( mt_tensor * x , int kernel_size , int stride , int * pad )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_avg_pool_2d`](../tensor.lm2#L340):**

```lm2
tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
```

**Implementation in header:** [mint.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1269) · [LMX adapter: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323)

Source: [mint.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-226) · [LMX adapter: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323) · [mint.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-227) · [LMX adapter: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323) · [mint.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1269) · [LMX adapter: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:227 (mint: mt_avg_pool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-227) · [LMX adapter: tensor.lm2:323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-323)


<a id="method-capi_cb788388ea32c9f6"></a>
## `mt_concat`

Concatenate several tensors at a certain axis

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inputs` | `@@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `num_inputs` | `int` | Number of entries in `inputs`. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_concat ( mt_tensor * * inputs , int num_inputs , int axis )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_concat`](../tensor.lm2#L582):**

```lm2
tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
```

**Implementation in header:** [mint.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1322) · [LMX adapter: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567)

Source: [mint.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-229) · [LMX adapter: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567) · [mint.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-230) · [LMX adapter: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567) · [mint.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1322) · [LMX adapter: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:230 (mint: mt_concat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-230) · [LMX adapter: tensor.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-567)


<a id="method-capi_6a205b43351af0cb"></a>
## `mt_convolve_2d`

Convolution 2d

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `w` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `stride` | `int` | Spatial step between neighboring pooling or convolution windows. † |
| `pads` | `@int` | Spatial padding extents applied around the input before pooling or convolution. † |
| `dilations` | `@int` | Kernel sampling dilation factors along the two spatial dimensions. † |
| `group` | `int` | Number of independent input/output channel groups in grouped convolution. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_convolve_2d ( mt_tensor * x , mt_tensor * w , mt_tensor * b , int stride , int * pads , int * dilations , int group )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_convolve_2d`](../tensor.lm2#L562):**

```lm2
tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
```

**Implementation in header:** [mint.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1520) · [LMX adapter: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539)

Source: [mint.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-231) · [LMX adapter: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539) · [mint.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-232) · [LMX adapter: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539) · [mint.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1520) · [LMX adapter: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:232 (mint: mt_convolve_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-232) · [LMX adapter: tensor.lm2:539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-539)


<a id="method-capi_68f8dd7124abbc89"></a>
## `mt_div`

Element-wise division

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_div`](../tensor.lm2#L743):**

```lm2
tensor\mint\mt_div(input_a input_b)
```

**Implementation in header:** [mint.h:1689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1689) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

Source: [mint.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-235) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-236) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:1689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1689) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:236 (mint: mt_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-236) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)


<a id="method-capi_4587ad6c4485d03e"></a>
## `mt_exp`

Element-wise exponentiation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_exp ( mt_tensor * a )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_exp`](../tensor.lm2#L714):**

```lm2
tensor\mint\mt_exp(input_a)
```

<a id="worked-capi_4587ad6c4485d03e"></a>
**LMX example · `mt_exp`**

Save the address returned by `mt_exp` and check it before accessing the data.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_exp(a)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mint.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1694) · [LMX adapter: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703)

Source: [mint.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-237) · [LMX adapter: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703) · [mint.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-238) · [LMX adapter: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703) · [mint.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1694) · [LMX adapter: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:238 (mint: mt_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-238) · [LMX adapter: tensor.lm2:703](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-703)


<a id="method-capi_c17d632f5a0cfc8f"></a>
## `mt_global_avg_pool_2d`

Pooling by taking average of each channel, reducing each channel's matrix into a single value, i.e., the mean.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_global_avg_pool_2d`](../tensor.lm2#L893):**

```lm2
tensor\mint\mt_global_avg_pool_2d(input_x)
```

**Implementation in header:** [mint.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1696) · [LMX adapter: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882)

Source: [mint.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-239) · [LMX adapter: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882) · [mint.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-241) · [LMX adapter: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882) · [mint.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1696) · [LMX adapter: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:241 (mint: mt_global_avg_pool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-241) · [LMX adapter: tensor.lm2:882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-882)


<a id="method-capi_790bfbde82b171bc"></a>
## `mt_image_resize`

Resize image to a certain target using bilinear interpolation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `target_height` | `int` | Requested image height in pixels. † |
| `target_width` | `int` | Requested image width in pixels. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_image_resize ( mt_tensor * t , int target_height , int target_width )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_image_resize`](../tensor.lm2#L298):**

```lm2
tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
```

<a id="worked-capi_790bfbde82b171bc"></a>
**LMX example · `mt_image_resize`**

Save the address returned by `mt_image_resize` and check it before accessing the data.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_image_resize(t target_height target_width)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mint.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283)

Source: [mint.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-242) · [LMX adapter: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283) · [mint.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-243) · [LMX adapter: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283) · [mint.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1723) · [LMX adapter: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:243 (mint: mt_image_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-243) · [LMX adapter: tensor.lm2:283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-283)


<a id="method-capi_1a1fc643fdb3f324"></a>
## `mt_image_standardize`

Standardize tensor RGB image. Both mu and std must have 3 elements.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `mu` | `@float` | Three per-channel RGB means subtracted from image values. † |
| `std` | `@float` | Three per-channel RGB standard deviations used as divisors. † |

```c
static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_image_standardize`](../tensor.lm2#L429):**

```lm2
tensor\mint\mt_image_standardize(input_t input_mu input_std)
```

**Implementation in header:** [mint.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1798) · [LMX adapter: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415)

Source: [mint.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-245) · [LMX adapter: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415) · [mint.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-246) · [LMX adapter: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415) · [mint.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1798) · [LMX adapter: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:246 (mint: mt_image_standardize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-246) · [LMX adapter: tensor.lm2:415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-415)


<a id="method-capi_5ddf7975f330e3f5"></a>
## `mt_instance_normalize`

Perform instance normalization

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `scale` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `epsilon` | `float` | Small value added to variance before the normalization square root. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_instance_normalize ( mt_tensor * t , mt_tensor * scale , mt_tensor * b , float epsilon )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_instance_normalize`](../tensor.lm2#L534):**

```lm2
tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
```

**Implementation in header:** [mint.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1812) · [LMX adapter: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517)

Source: [mint.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-247) · [LMX adapter: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517) · [mint.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-248) · [LMX adapter: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517) · [mint.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1812) · [LMX adapter: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:248 (mint: mt_instance_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-248) · [LMX adapter: tensor.lm2:517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-517)


<a id="method-capi_ec3cfd4dd518c4ef"></a>
## `mt_layer_debug_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `@mt_layer` | Layer record whose operation kind, connectivity, tensor indices, and operation parameters are inspected. † |

```c
static inline void mt_layer_debug_info ( mt_layer * l )
```

**Native result:** `void`.

**Call shape [`mt_layer_debug_info`](../tensor.lm2#L689):**

```lm2
tensor\mint\mt_layer_debug_info(input_l)
```

**Implementation in header:** [mint.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4187) · [LMX adapter: tensor.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-684)

Source: [mint.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-392) · [LMX adapter: tensor.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-684)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:392 (mint: mt_layer_debug_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-392) · [LMX adapter: tensor.lm2:684](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-684)


<a id="method-capi_6d1b16293d2ef2f6"></a>
## `mt_layer_kind_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kind` | `mt_layer_kind` | Layer-operation enum translated to its readable name. † |

**LMX result type:** `const: @char`.

```c
static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )
```

**Native result:** `const char *`.

**Call shape [`mt_layer_kind_to_string`](../tensor.lm2#L612):**

```lm2
tensor\mint\mt_layer_kind_to_string(input_kind)
```

<a id="worked-capi_6d1b16293d2ef2f6"></a>
**LMX example · `mt_layer_kind_to_string`**

Save the address returned by `mt_layer_kind_to_string` and check it before accessing the data.

```lm2
const: @char: address := tensor\mint\mt_layer_kind_to_string(kind)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mint.h:3621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3621) · [LMX adapter: tensor.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-607)

Source: [mint.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-391) · [LMX adapter: tensor.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-607)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:391 (mint: mt_layer_kind_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-391) · [LMX adapter: tensor.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-607)


<a id="method-capi_9c8d1033dfe4b583"></a>
## `mt_leaky_relu_inplace`

Leaky relu

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `alpha` | `float` | Slope multiplying negative input values. † |

```c
static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_leaky_relu_inplace`](../tensor.lm2#L139):**

```lm2
tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
```

**Implementation in header:** [mint.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1869) · [LMX adapter: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127)

Source: [mint.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-250) · [LMX adapter: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127) · [mint.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-251) · [LMX adapter: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127) · [mint.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1869) · [LMX adapter: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:251 (mint: mt_leaky_relu_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-251) · [LMX adapter: tensor.lm2:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-127)


<a id="method-capi_b29a051fc5257f8b"></a>
## `mt_local_response_norm`

Local response norm, as introduced in AlexNet paper

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `size` | `int` | Number of neighboring channels included in local response normalization. † |
| `alpha` | `float` | Multiplier of the neighboring squared-value sum in the normalization denominator. † |
| `beta` | `float` | Exponent applied to the normalization denominator. † |
| `k` | `float` | Constant offset added to the normalization denominator before exponentiation. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_local_response_norm ( mt_tensor * t , int size , float alpha , float beta , float k )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_local_response_norm`](../tensor.lm2#L220):**

```lm2
tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
```

**Implementation in header:** [mint.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1875) · [LMX adapter: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201)

Source: [mint.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-252) · [LMX adapter: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201) · [mint.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-253) · [LMX adapter: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201) · [mint.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1875) · [LMX adapter: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:253 (mint: mt_local_response_norm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-253) · [LMX adapter: tensor.lm2:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-201)


<a id="method-capi_0a4443a4477ca02f"></a>
## `mt_matmul`

Matrix multiplication. Both a and b must have 2 dimensions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_matmul`](../tensor.lm2#L755):**

```lm2
tensor\mint\mt_matmul(input_a input_b)
```

<a id="worked-capi_0a4443a4477ca02f"></a>
**LMX example · `mt_matmul`**

Save the address returned by `mt_matmul` and check it before accessing the data.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_matmul(a b)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mint.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2171) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

Source: [mint.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-255) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-256) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2171) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:256 (mint: mt_matmul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-256) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

<a id="scenario-more_science_mint_matrix_product"></a>
**A Mint matrix product**

Multiply the 2×2 matrices [[1,2],[3,4]] and [[2,0],[1,2]], with elements stored by rows.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/tensor.lm2"

MintMatrixProduct:
    return: int
    run:
        [2]int: shape := [2, 2]
        [4]float: av := [1, 2, 3, 4]
        [4]float: bv := [2, 0, 1, 2]
        [4]float: expected := [4, 4, 10, 8]
        @tensor\mint\mt_tensor: a := tensor\mt_tensor_alloc_values(@shape[0] 2 @av[0])
        @tensor\mint\mt_tensor: b := tensor\mt_tensor_alloc_values(@shape[0] 2 @bv[0])
        Standard\assert(a != 0 && b != 0)
        @tensor\mint\mt_tensor: out := tensor\mt_matmul(a b)
        Standard\assert(out != 0)
        Standard\assert(out\ndim = 2 && out\shape[0] = 2 && out\shape[1] = 2)
        int: i := 0
        while: i < 4
            Standard\assert(out\data[i] = expected[i])
            i := i + 1
        tensor\mt_tensor_free(out)
        tensor\mt_tensor_free(b)
        tensor\mt_tensor_free(a)
        Standard\puts("matrix product = [[4, 4], [10, 8]]")
        return: 0
```

The product is [[4,4],[10,8]]. Check every coordinate and release both input tensors and the separate result.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mint_matrix_product.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e14346718031e20b"></a>
## `mt_max`

Find maximum values along dimensions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |
| `keep_dims` | `int` | Keep the reduced dimension with length one instead of removing it. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_max ( mt_tensor * input , int axis , int keep_dims )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_max`](../tensor.lm2#L240):**

```lm2
tensor\mint\mt_max(input_input input_axis input_keep_dims)
```

<a id="worked-capi_e14346718031e20b"></a>
**LMX example · `mt_max`**

Save the address returned by `mt_max` and check it before accessing the data.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_max(input axis keep_dims)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mint.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2429) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

Source: [mint.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-260) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-261) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2429) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:261 (mint: mt_max)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-261) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)


<a id="method-capi_d437989e58b19361"></a>
## `mt_maxpool_2d`

This function performs 2D max pooling on a 4D input tensor (NCHW format). It slides a kernel over the input, selecting the maximum value in each of the window.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Input tensor in NCHW format (Batch, Channels, Height, Width) |
| `kernel_size` | `int` | Size of the pooling window (assumed square) |
| `stride` | `int` | Step size of the kernel |
| `pads` | `@int` | Array of padding values [pad_top, pad_left, pad_bottom, pad_right] |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_maxpool_2d ( mt_tensor * x , int kernel_size , int stride , int * pads )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_maxpool_2d`](../tensor.lm2#L362):**

```lm2
tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
```

**Implementation in header:** [mint.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2204) · [LMX adapter: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344)

Source: [mint.h:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2195) · [LMX adapter: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344) · [mint.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-258) · [LMX adapter: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344) · [mint.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2204) · [LMX adapter: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:258 (mint: mt_maxpool_2d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-258) · [LMX adapter: tensor.lm2:344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-344)


<a id="method-capi_51a4568d2922a976"></a>
## `mt_mean`

Find mean values along dimensions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |
| `keep_dims` | `int` | Keep the reduced dimension with length one instead of removing it. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_mean ( mt_tensor * input , int axis , int keep_dims )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_mean`](../tensor.lm2#L253):**

```lm2
tensor\mint\mt_mean(input_input input_axis input_keep_dims)
```

**Implementation in header:** [mint.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2433) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

Source: [mint.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-262) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-263) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2433) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:263 (mint: mt_mean)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-263) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)


<a id="method-capi_955e8c53bd63686b"></a>
## `mt_min`

Find minimum values along dimensions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |
| `keep_dims` | `int` | Keep the reduced dimension with length one instead of removing it. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_min ( mt_tensor * input , int axis , int keep_dims )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_min`](../tensor.lm2#L266):**

```lm2
tensor\mint\mt_min(input_input input_axis input_keep_dims)
```

**Implementation in header:** [mint.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2448) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

Source: [mint.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-264) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-265) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2448) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:265 (mint: mt_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-265) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)


<a id="method-capi_84fa6a45c30c06f6"></a>
## `mt_model_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model` | `@mt_model` | Loaded model containing the layer graph, tensor storage, and named input/output mappings. † |

```c
static inline void mt_model_free ( mt_model * model )
```

**Native result:** `void`.

**Call shape [`mt_model_free`](../tensor.lm2#L698):**

```lm2
tensor\mint\mt_model_free(input_model)
```

**Implementation in header:** [mint.h:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3590) · [LMX adapter: tensor.lm2:694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-694)

Source: [mint.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-382) · [LMX adapter: tensor.lm2:694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-694)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:382 (mint: mt_model_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-382) · [LMX adapter: tensor.lm2:694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-694)


<a id="method-capi_8f68a748d7ba8213"></a>
## `mt_model_get_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model` | `@mt_model` | Loaded model containing the layer graph, tensor storage, and named input/output mappings. † |
| `name` | `const: @char` | Model output name selecting the result tensor to retrieve. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )
```

**Native result:** `mt_tensor *`.

**Call shape [`mt_model_get_output`](../tensor.lm2#L95):**

```lm2
tensor\mint\mt_model_get_output(input_model input_name)
```

**Implementation in header:** [mint.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4105) · [LMX adapter: tensor.lm2:88](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-88)

Source: [mint.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-383) · [LMX adapter: tensor.lm2:88](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-88)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:383 (mint: mt_model_get_output)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-383) · [LMX adapter: tensor.lm2:88](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-88)


<a id="method-capi_a93e2069b73af6a2"></a>
## `mt_model_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@mt_model`.

```c
static inline mt_model * mt_model_load ( const char * filename )
```

**Native result:** `mt_model *`.

**Call shape [`mt_model_load`](../tensor.lm2#L13):**

```lm2
tensor\mint\mt_model_load(input_filename)
```

**Implementation in header:** [mint.h:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3570) · [LMX adapter: tensor.lm2:8](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-8)

Source: [mint.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-381) · [LMX adapter: tensor.lm2:8](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-8)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:381 (mint: mt_model_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-381) · [LMX adapter: tensor.lm2:8](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-8)


<a id="method-capi_40288704a13c54d4"></a>
## `mt_model_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model` | `@mt_model` | Loaded model containing the layer graph, tensor storage, and named input/output mappings. † |
| `callbak` | `mt_model_run_callbak_callback` | Progress callback receiving the current layer index, total layer count, and application data. † |
| `data` | `@` | Application data forwarded to the layer-progress callback. † |

```c
static inline void mt_model_run ( mt_model * model , void ( * callbak ) ( int layer_index , int layer_count , void * data ) , void * data )
```

**Native result:** `void`.

**Call shape [`mt_model_run`](../tensor.lm2#L122):**

```lm2
tensor\mint\mt_model_run(input_model input_callbak input_data)
```

**Implementation in header:** [mint.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4120) · [LMX adapter: tensor.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-113)

Source: [mint.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-384) · [LMX adapter: tensor.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-113)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:384 (mint: mt_model_run)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-384) · [LMX adapter: tensor.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-113)


<a id="method-capi_12add7468f0c2c38"></a>
## `mt_model_set_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model` | `@mt_model` | Loaded model containing the layer graph, tensor storage, and named input/output mappings. † |
| `name` | `const: @char` | Model input name selecting which input tensor is assigned. † |
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )
```

**Native result:** `void`.

**Call shape [`mt_model_set_input`](../tensor.lm2#L108):**

```lm2
tensor\mint\mt_model_set_input(input_model input_name input_t)
```

**Implementation in header:** [mint.h:4172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4172) · [LMX adapter: tensor.lm2:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-100)

Source: [mint.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-388) · [LMX adapter: tensor.lm2:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-100)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:388 (mint: mt_model_set_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-388) · [LMX adapter: tensor.lm2:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-100)


<a id="method-capi_450a7a5d21c3a3c2"></a>
## `mt_mul`

Element-wise multiplication

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_mul`](../tensor.lm2#L767):**

```lm2
tensor\mint\mt_mul(input_a input_b)
```

**Implementation in header:** [mint.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2453) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

Source: [mint.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-266) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-267) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2453) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:267 (mint: mt_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-267) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)


<a id="method-capi_f06cb40a7ade7d6a"></a>
## `mt_reduce`

Generic reduce function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |
| `reduce_op` | `mt_reduce_func` | Binary scalar function combining the running accumulator with the next tensor value. † |
| `init_val` | `float` | Initial scalar accumulator for each reduction. † |
| `keep_dims` | `int` | Keep the reduced dimension with length one instead of removing it. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_reduce ( mt_tensor * t , int axis , mt_reduce_func reduce_op , float init_val , int keep_dims )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_reduce`](../tensor.lm2#L387):**

```lm2
tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
```

**Implementation in header:** [mint.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367)

Source: [mint.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-268) · [LMX adapter: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367) · [mint.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-269) · [LMX adapter: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367) · [mint.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2675) · [LMX adapter: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:269 (mint: mt_reduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-269) · [LMX adapter: tensor.lm2:367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-367)


<a id="method-capi_2fee9d9ad6b51807"></a>
## `mt_relu_inplace`

Relu activation function, in-place version.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_relu_inplace ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_relu_inplace`](../tensor.lm2#L823):**

```lm2
tensor\mint\mt_relu_inplace(input_t)
```

<a id="worked-capi_2fee9d9ad6b51807"></a>
**LMX example · `mt_relu_inplace`**

Count calls to `mt_relu_inplace` while processing the next item.

```lm2
if: hasItem
    tensor\mint\mt_relu_inplace(t)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [mint.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2719) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

Source: [mint.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-271) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-272) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2719) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:272 (mint: mt_relu_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-272) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)


<a id="method-capi_0adfb184da699e0c"></a>
## `mt_sigmoid_inplace`

Sigmoid activation function, in-place version.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_sigmoid_inplace ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_sigmoid_inplace`](../tensor.lm2#L834):**

```lm2
tensor\mint\mt_sigmoid_inplace(input_t)
```

**Implementation in header:** [mint.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2771) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

Source: [mint.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-273) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-274) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2771) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:274 (mint: mt_sigmoid_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-274) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)


<a id="method-capi_629e7060c7e095e7"></a>
## `mt_softmax`

softmax

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_softmax`](../tensor.lm2#L180):**

```lm2
tensor\mint\mt_softmax(input_input input_axis)
```

**Implementation in header:** [mint.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2780) · [LMX adapter: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167)

Source: [mint.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-275) · [LMX adapter: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167) · [mint.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-276) · [LMX adapter: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167) · [mint.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2780) · [LMX adapter: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:276 (mint: mt_softmax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-276) · [LMX adapter: tensor.lm2:167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-167)


<a id="method-capi_1fa233b5800a3352"></a>
## `mt_sub`

Element-wise subtraction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_sub`](../tensor.lm2#L779):**

```lm2
tensor\mint\mt_sub(input_a input_b)
```

**Implementation in header:** [mint.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2804) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

Source: [mint.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-277) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-278) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718) · [mint.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2804) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:278 (mint: mt_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-278) · [LMX adapter: tensor.lm2:718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-718)


<a id="method-capi_abcf1e70168650a7"></a>
## `mt_sum`

Find sum values along dimensions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |
| `keep_dims` | `int` | Keep the reduced dimension with length one instead of removing it. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_sum ( mt_tensor * input , int axis , int keep_dims )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_sum`](../tensor.lm2#L279):**

```lm2
tensor\mint\mt_sum(input_input input_axis input_keep_dims)
```

**Implementation in header:** [mint.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2809) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

Source: [mint.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-279) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-280) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225) · [mint.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2809) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:280 (mint: mt_sum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-280) · [LMX adapter: tensor.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-225)


<a id="method-capi_7b860fe894029519"></a>
## `mt_tensor_alloc`

Allocate tensor without value initialization

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@int` | Array of tensor dimension lengths in storage order. † |
| `ndim` | `int` | Number of tensor dimensions listed in shape. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc`](../tensor.lm2#L31):**

```lm2
tensor\mint\mt_tensor_alloc(input_shape input_ndim)
```

**Implementation in header:** [mint.h:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3185) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

Source: [mint.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-289) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18) · [mint.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-290) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18) · [mint.h:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3185) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:290 (mint: mt_tensor_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-290) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)


<a id="method-capi_3187fe68c01b575c"></a>
## `mt_tensor_alloc_fill`

Allocate tensor and fill the data with a consant value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@int` | Array of tensor dimension lengths in storage order. † |
| `ndim` | `int` | Number of tensor dimensions listed in shape. † |
| `value` | `float` | Scalar used to initialize every tensor element. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_fill ( int * shape , int ndim , float value )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc_fill`](../tensor.lm2#L63):**

```lm2
tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
```

**Implementation in header:** [mint.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3199) · [LMX adapter: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48)

Source: [mint.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-291) · [LMX adapter: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48) · [mint.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-292) · [LMX adapter: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48) · [mint.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3199) · [LMX adapter: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:292 (mint: mt_tensor_alloc_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-292) · [LMX adapter: tensor.lm2:48](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-48)


<a id="method-capi_5b685e55776bfcfb"></a>
## `mt_tensor_alloc_random`

Allocate tensor and fill the data with random values, ranging from 0 to 1

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@int` | Array of tensor dimension lengths in storage order. † |
| `ndim` | `int` | Number of tensor dimensions listed in shape. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc_random`](../tensor.lm2#L43):**

```lm2
tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
```

**Implementation in header:** [mint.h:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3217) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

Source: [mint.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-295) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18) · [mint.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-296) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18) · [mint.h:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3217) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:296 (mint: mt_tensor_alloc_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-296) · [LMX adapter: tensor.lm2:18](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-18)


<a id="method-capi_3f49313fce314214"></a>
## `mt_tensor_alloc_values`

Allocate tensor and fill the data with a specified array of values

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@int` | Array of tensor dimension lengths in storage order. † |
| `ndim` | `int` | Number of tensor dimensions listed in shape. † |
| `values` | `@float` | Input array whose values initialize the tensor storage. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_values ( int * shape , int ndim , float * values )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc_values`](../tensor.lm2#L83):**

```lm2
tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
```

**Implementation in header:** [mint.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3208) · [LMX adapter: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68)

Source: [mint.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-293) · [LMX adapter: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68) · [mint.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-294) · [LMX adapter: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68) · [mint.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3208) · [LMX adapter: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:294 (mint: mt_tensor_alloc_values)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-294) · [LMX adapter: tensor.lm2:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-68)


<a id="method-capi_62bcc0a0d156c544"></a>
## `mt_tensor_clone`

Clone a tensor. The new tensor will manage its own memory region for its data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_clone`](../tensor.lm2#L794):**

```lm2
tensor\mint\mt_tensor_clone(input_t)
```

**Implementation in header:** [mint.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-744) · [LMX adapter: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783)

Source: [mint.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-297) · [LMX adapter: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783) · [mint.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-299) · [LMX adapter: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783) · [mint.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-744) · [LMX adapter: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:299 (mint: mt_tensor_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-299) · [LMX adapter: tensor.lm2:783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-783)


<a id="method-capi_8ec8ab463f0558b0"></a>
## `mt_tensor_count_element`

Get the number of elements of a tensor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `int`.

```c
static inline int mt_tensor_count_element ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `int`.

**Call shape [`mt_tensor_count_element`](../tensor.lm2#L809):**

```lm2
tensor\mint\mt_tensor_count_element(input_t)
```

**Implementation in header:** [mint.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-748) · [LMX adapter: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798)

Source: [mint.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-300) · [LMX adapter: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798) · [mint.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-301) · [LMX adapter: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798) · [mint.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-748) · [LMX adapter: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:301 (mint: mt_tensor_count_element)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-301) · [LMX adapter: tensor.lm2:798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-798)


<a id="method-capi_d3f80f258667dbd9"></a>
## `mt_tensor_debug_info`

Helper function to print tensor summary

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_debug_info ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_debug_info`](../tensor.lm2#L845):**

```lm2
tensor\mint\mt_tensor_debug_info(input_t)
```

**Implementation in header:** [mint.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3226) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

Source: [mint.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-302) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-303) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3226) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:303 (mint: mt_tensor_debug_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-303) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)


<a id="method-capi_71ba831c07f927f5"></a>
## `mt_tensor_free`

Free tensor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_free ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_free`](../tensor.lm2#L856):**

```lm2
tensor\mint\mt_tensor_free(input_t)
```

<a id="worked-capi_71ba831c07f927f5"></a>
**LMX example · `mt_tensor_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    tensor\mint\mt_tensor_free(t)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mt_tensor_free`.

**Implementation in header:** [mint.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3272) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

Source: [mint.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-304) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-305) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3272) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:305 (mint: mt_tensor_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-305) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)


<a id="method-capi_2e17e0f214a978b2"></a>
## `mt_tensor_load_image`

Load image as a tensor with shape of CxHxW. C is the number of channel, H is the image height, and W is the image width

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `@char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@mt_tensor`.

```c
mt_tensor * mt_tensor_load_image ( char * filename )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_load_image`](../tensor.lm2#L679):**

```lm2
tensor\mint\mt_tensor_load_image(input_filename)
```

<a id="worked-capi_2e17e0f214a978b2"></a>
**LMX example · `mt_tensor_load_image`**

Save the address returned by `mt_tensor_load_image` and check it before accessing the data.

```lm2
@tensor\mint\mt_tensor: address := tensor\mint\mt_tensor_load_image(filename)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mint.h:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3281) · [LMX adapter: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667)

Source: [mint.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-306) · [LMX adapter: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667) · [mint.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-308) · [LMX adapter: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667) · [mint.h:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3281) · [LMX adapter: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:308 (mint: mt_tensor_load_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-308) · [LMX adapter: tensor.lm2:667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-667)


<a id="method-capi_545a72391594ef55"></a>
## `mt_tensor_pad`

This function pads a tensor with up to 4 dimensions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Input tensor to be padded |
| `pads` | `@int` | Array specifying padding for each dimension (before and after) |
| `mode` | `mt_pad_mode` | Padding mode (only MT_PAD_REFLECT is implemented for now) |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_pad ( mt_tensor * t , int * pads , mt_pad_mode mode )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_pad`](../tensor.lm2#L486):**

```lm2
tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
```

<details>
<summary>Details from the library documentation</summary>

constant_val: Value for constant padding (unused in reflect mode)

</details>

**Implementation in header:** [mint.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2271) · [LMX adapter: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471)

Source: [mint.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2264) · [LMX adapter: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471) · [mint.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-310) · [LMX adapter: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471) · [mint.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2271) · [LMX adapter: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:310 (mint: mt_tensor_pad)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-310) · [LMX adapter: tensor.lm2:471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-471)


<a id="method-capi_eb0c11df479e7466"></a>
## `mt_tensor_permute_dims`

Main permute function that selects the appropriate implementation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `dims` | `@int` | Array mapping each new dimension to its original dimension index. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_permute_dims`](../tensor.lm2#L447):**

```lm2
tensor\mint\mt_tensor_permute_dims(input_t input_dims)
```

**Implementation in header:** [mint.h:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2660) · [LMX adapter: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434)

Source: [mint.h:2659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2659) · [LMX adapter: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434) · [mint.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-312) · [LMX adapter: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434) · [mint.h:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2660) · [LMX adapter: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:312 (mint: mt_tensor_permute_dims)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-312) · [LMX adapter: tensor.lm2:434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-434)


<a id="method-capi_927be6f2cd9bff60"></a>
## `mt_tensor_print`

Print tensor content representation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_print ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_print`](../tensor.lm2#L867):**

```lm2
tensor\mint\mt_tensor_print(input_t)
```

**Implementation in header:** [mint.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3035) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

Source: [mint.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-313) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-314) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3035) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:314 (mint: mt_tensor_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-314) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)


<a id="method-capi_73d23ad378630020"></a>
## `mt_tensor_reshape_inplace`

Reshape tensor in-place. The old and new shape should be compatible.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `new_shape` | `@int` | New dimension lengths describing the same tensor elements. † |
| `new_ndim` | `int` | Number of dimensions in new_shape. † |

```c
static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_reshape_inplace`](../tensor.lm2#L466):**

```lm2
tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
```

**Implementation in header:** [mint.h:3070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3070) · [LMX adapter: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452)

Source: [mint.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-315) · [LMX adapter: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452) · [mint.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-316) · [LMX adapter: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452) · [mint.h:3070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3070) · [LMX adapter: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:316 (mint: mt_tensor_reshape_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-316) · [LMX adapter: tensor.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-452)


<a id="method-capi_ad9ec8914531a3dc"></a>
## `mt_tensor_slice`

Tensor slice

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `starts` | `@int` | Starting indices of slices along the selected axes. † |
| `ends` | `@int` | Exclusive ending indices of slices along the selected axes. † |
| `axes` | `@int` | Tensor dimensions to slice. † |
| `steps` | `@int` | Index increments for the corresponding slices. † |
| `num_axes` | `int` | Number of entries in `axes`. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_slice ( mt_tensor * t , int * starts , int * ends , int * axes , int * steps , int num_axes )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_slice`](../tensor.lm2#L512):**

```lm2
tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
```

**Implementation in header:** [mint.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2883) · [LMX adapter: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491)

Source: [mint.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-318) · [LMX adapter: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491) · [mint.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-319) · [LMX adapter: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491) · [mint.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2883) · [LMX adapter: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:319 (mint: mt_tensor_slice)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-319) · [LMX adapter: tensor.lm2:491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-491)


<a id="method-capi_33e9a4129d882ff6"></a>
## `mt_tensor_split`

Split tensor into `n_split` parts

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |
| `splits` | `@int` | Length of each output part along the split axis. † |
| `n_split` | `int` | Number of entries in `splits`. † |
| `out` | `@@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_split ( mt_tensor * t , int axis , int * splits , int n_split , mt_tensor * * out )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_split`](../tensor.lm2#L410):**

```lm2
tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
```

**Implementation in header:** [mint.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3095) · [LMX adapter: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392)

Source: [mint.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-321) · [LMX adapter: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392) · [mint.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-322) · [LMX adapter: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392) · [mint.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3095) · [LMX adapter: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:322 (mint: mt_tensor_split)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-322) · [LMX adapter: tensor.lm2:392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-392)


<a id="method-capi_62863910810296d9"></a>
## `mt_tensor_squeeze_inplace`

Squeeze tensor at given axis

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_squeeze_inplace`](../tensor.lm2#L878):**

```lm2
tensor\mint\mt_tensor_squeeze_inplace(input_t)
```

**Implementation in header:** [mint.h:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3160) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

Source: [mint.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-326) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-327) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813) · [mint.h:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3160) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:327 (mint: mt_tensor_squeeze_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-327) · [LMX adapter: tensor.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-813)


<a id="method-capi_2c4717a9147186af"></a>
## `mt_tensor_unsqueeze_inplace`

Unsqueeze at given axis

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Position at which a new length-one dimension is inserted. † |

```c
static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `void`.

**Call shape [`mt_tensor_unsqueeze_inplace`](../tensor.lm2#L196):**

```lm2
tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
```

**Implementation in header:** [mint.h:3152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3152) · [LMX adapter: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184)

Source: [mint.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-324) · [LMX adapter: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184) · [mint.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-325) · [LMX adapter: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184) · [mint.h:3152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3152) · [LMX adapter: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:325 (mint: mt_tensor_unsqueeze_inplace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-325) · [LMX adapter: tensor.lm2:184](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-184)


<a id="method-capi_3836ad0fea24b776"></a>
## `mt_upsample`

Upsample 4D tensor (NCHW, a batch of images). The scaling mode 0: nearest, 1: bilinear.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `x_scale` | `float` | Scale factor for the image width. † |
| `y_scale` | `float` | Scale factor for the image height. † |
| `mode` | `int` | Interpolation selector: 1 selects bilinear interpolation; 0 is reserved for the currently unimplemented nearest mode. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_upsample ( mt_tensor * input , float x_scale , float y_scale , int mode )
```

**Build requirements**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

**Native result:** `mt_tensor *`.

**Call shape [`mt_upsample`](../tensor.lm2#L162):**

```lm2
tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
```

**Implementation in header:** [mint.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2813) · [LMX adapter: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144)

Source: [mint.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-281) · [LMX adapter: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144) · [mint.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-283) · [LMX adapter: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144) · [mint.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2813) · [LMX adapter: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [C source: mint.h:283 (mint: mt_upsample)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-283) · [LMX adapter: tensor.lm2:144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftensor.lm2&lang=en#line-144)
