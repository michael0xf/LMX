# tensors:mint — method reference

Pinned source version: `pinned upstream snapshot 2025-07-19`. License: NOASSERTION.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e7e7b4bb34eabf47"></a>
## `mt_adaptive_avg_pool_2d`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Adaptive version of average pooling. This typically allows the use of any arbitrary input size to obtain consistent size for the intermediate layer representation.

**Native result:** `mt_tensor *`.

**Call shape [`mt_adaptive_avg_pool_2d`](../tensor.lm2#L316):**

```lm2
tensor\mint\mt_adaptive_avg_pool_2d(input_x input_out_h input_out_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-765)

Source: [mint.h:216](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L216) · [mint.h:219](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219) · [mint.h:765](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L765)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_adaptive_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219)


<a id="method-capi_fc09cdc183d52517"></a>
## `mt_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise addition

**Native result:** `mt_tensor *`.

**Call shape [`mt_add`](../tensor.lm2#L727):**

```lm2
tensor\mint\mt_add(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1233)

Source: [mint.h:220](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L220) · [mint.h:221](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221) · [mint.h:1233](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_add](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221)


<a id="method-capi_f23a2c432d8b3834"></a>
## `mt_affine`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Affine transformation, i.e., matmul(x, w) + b. Tensor b needs to have one dimension with length of matmul result's trailing dimension. The addition operation will broadcast b along matmul(x, w)'s first dimension.

**Native result:** `mt_tensor *`.

**Call shape [`mt_affine`](../tensor.lm2#L909):**

```lm2
tensor\mint\mt_affine(input_x input_w input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1249)

Source: [mint.h:222](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L222) · [mint.h:225](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225) · [mint.h:1249](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1249)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_affine](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225)


<a id="method-capi_8766bad795ecbff4"></a>
## `mt_avg_pool_2d`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Average pooling

**Native result:** `mt_tensor *`.

**Call shape [`mt_avg_pool_2d`](../tensor.lm2#L338):**

```lm2
tensor\mint\mt_avg_pool_2d(input_x input_kernel_size input_stride input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1269)

Source: [mint.h:226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L226) · [mint.h:227](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227) · [mint.h:1269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1269)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227)


<a id="method-capi_cb788388ea32c9f6"></a>
## `mt_concat`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Concatenate several tensors at a certain axis

**Native result:** `mt_tensor *`.

**Call shape [`mt_concat`](../tensor.lm2#L579):**

```lm2
tensor\mint\mt_concat(input_inputs input_num_inputs input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1322)

Source: [mint.h:229](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L229) · [mint.h:230](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230) · [mint.h:1322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1322)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_concat](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230)


<a id="method-capi_6a205b43351af0cb"></a>
## `mt_convolve_2d`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Convolution 2d

**Native result:** `mt_tensor *`.

**Call shape [`mt_convolve_2d`](../tensor.lm2#L559):**

```lm2
tensor\mint\mt_convolve_2d(input_x input_w input_b input_stride input_pads input_dilations input_group)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1520)

Source: [mint.h:231](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L231) · [mint.h:232](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232) · [mint.h:1520](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1520)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_convolve_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232)


<a id="method-capi_68f8dd7124abbc89"></a>
## `mt_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise division

**Native result:** `mt_tensor *`.

**Call shape [`mt_div`](../tensor.lm2#L739):**

```lm2
tensor\mint\mt_div(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1689)

Source: [mint.h:235](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L235) · [mint.h:236](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236) · [mint.h:1689](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1689)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_div](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236)


<a id="method-capi_4587ad6c4485d03e"></a>
## `mt_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_exp ( mt_tensor * a )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise exponentiation

**Native result:** `mt_tensor *`.

**Call shape [`mt_exp`](../tensor.lm2#L710):**

```lm2
tensor\mint\mt_exp(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1694)

Source: [mint.h:237](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L237) · [mint.h:238](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238) · [mint.h:1694](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1694)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_exp](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238)


<a id="method-capi_c17d632f5a0cfc8f"></a>
## `mt_global_avg_pool_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Pooling by taking average of each channel, reducing each channel's matrix into a single value, i.e., the mean.

**Native result:** `mt_tensor *`.

**Call shape [`mt_global_avg_pool_2d`](../tensor.lm2#L889):**

```lm2
tensor\mint\mt_global_avg_pool_2d(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1696)

Source: [mint.h:239](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L239) · [mint.h:241](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241) · [mint.h:1696](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1696)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_global_avg_pool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241)


<a id="method-capi_790bfbde82b171bc"></a>
## `mt_image_resize`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Resize image to a certain target using bilinear interpolation

**Native result:** `mt_tensor *`.

**Call shape [`mt_image_resize`](../tensor.lm2#L296):**

```lm2
tensor\mint\mt_image_resize(input_t input_target_height input_target_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1723)

Source: [mint.h:242](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L242) · [mint.h:243](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243) · [mint.h:1723](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1723)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_image_resize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243)


<a id="method-capi_1a1fc643fdb3f324"></a>
## `mt_image_standardize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `mu` | `@float` | Three per-channel RGB means subtracted from image values. † |
| `std` | `@float` | Three per-channel RGB standard deviations used as divisors. † |

```c
static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Standardize tensor RGB image. Both mu and std must have 3 elements.

**Native result:** `void`.

**Call shape [`mt_image_standardize`](../tensor.lm2#L426):**

```lm2
tensor\mint\mt_image_standardize(input_t input_mu input_std)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1798](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1798)

Source: [mint.h:245](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L245) · [mint.h:246](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246) · [mint.h:1798](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1798)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_image_standardize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246)


<a id="method-capi_5ddf7975f330e3f5"></a>
## `mt_instance_normalize`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Perform instance normalization

**Native result:** `mt_tensor *`.

**Call shape [`mt_instance_normalize`](../tensor.lm2#L531):**

```lm2
tensor\mint\mt_instance_normalize(input_t input_scale input_b input_epsilon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1812)

Source: [mint.h:247](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L247) · [mint.h:248](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248) · [mint.h:1812](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1812)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_instance_normalize](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248)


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

**Call shape [`mt_layer_debug_info`](../tensor.lm2#L685):**

```lm2
tensor\mint\mt_layer_debug_info(input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4187)

Source: [mint.h:392](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_layer_debug_info](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)


<a id="method-capi_6d1b16293d2ef2f6"></a>
## `mt_layer_kind_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `kind` | `mt_layer_kind` | Layer-operation enum translated to its readable name. † |

**LMX result type:** `const_char_ptr`.

```c
static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )
```

**Native result:** `const char *`.

**Call shape [`mt_layer_kind_to_string`](../tensor.lm2#L609):**

```lm2
tensor\mint\mt_layer_kind_to_string(input_kind)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3621)

Source: [mint.h:391](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_layer_kind_to_string](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)


<a id="method-capi_9c8d1033dfe4b583"></a>
## `mt_leaky_relu_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `alpha` | `float` | Slope multiplying negative input values. † |

```c
static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Leaky relu

**Native result:** `void`.

**Call shape [`mt_leaky_relu_inplace`](../tensor.lm2#L138):**

```lm2
tensor\mint\mt_leaky_relu_inplace(input_t input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1869)

Source: [mint.h:250](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L250) · [mint.h:251](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251) · [mint.h:1869](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1869)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_leaky_relu_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251)


<a id="method-capi_b29a051fc5257f8b"></a>
## `mt_local_response_norm`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Local response norm, as introduced in AlexNet paper

**Native result:** `mt_tensor *`.

**Call shape [`mt_local_response_norm`](../tensor.lm2#L218):**

```lm2
tensor\mint\mt_local_response_norm(input_t input_size input_alpha input_beta input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-1875)

Source: [mint.h:252](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L252) · [mint.h:253](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253) · [mint.h:1875](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1875)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_local_response_norm](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253)


<a id="method-capi_0a4443a4477ca02f"></a>
## `mt_matmul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Matrix multiplication. Both a and b must have 2 dimensions.

**Native result:** `mt_tensor *`.

**Call shape [`mt_matmul`](../tensor.lm2#L751):**

```lm2
tensor\mint\mt_matmul(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2171)

Source: [mint.h:255](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L255) · [mint.h:256](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256) · [mint.h:2171](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2171)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_matmul](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256)


<a id="method-capi_e14346718031e20b"></a>
## `mt_max`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find maximum values along dimensions

**Native result:** `mt_tensor *`.

**Call shape [`mt_max`](../tensor.lm2#L238):**

```lm2
tensor\mint\mt_max(input_input input_axis input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2429)

Source: [mint.h:260](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L260) · [mint.h:261](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261) · [mint.h:2429](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2429)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_max](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261)


<a id="method-capi_d437989e58b19361"></a>
## `mt_maxpool_2d`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

This function performs 2D max pooling on a 4D input tensor (NCHW format). It slides a kernel over the input, selecting the maximum value in each of the window.

**Native result:** `mt_tensor *`.

**Call shape [`mt_maxpool_2d`](../tensor.lm2#L360):**

```lm2
tensor\mint\mt_maxpool_2d(input_x input_kernel_size input_stride input_pads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2204)

Source: [mint.h:2195](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2195) · [mint.h:258](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258) · [mint.h:2204](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2204)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Pooling layer](https://en.wikipedia.org/wiki/Pooling_layer) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Convolutional neural network](https://en.wikipedia.org/wiki/Convolutional_neural_network) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_maxpool_2d](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258)


<a id="method-capi_51a4568d2922a976"></a>
## `mt_mean`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find mean values along dimensions

**Native result:** `mt_tensor *`.

**Call shape [`mt_mean`](../tensor.lm2#L251):**

```lm2
tensor\mint\mt_mean(input_input input_axis input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2433)

Source: [mint.h:262](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L262) · [mint.h:263](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263) · [mint.h:2433](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2433)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_mean](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263)


<a id="method-capi_955e8c53bd63686b"></a>
## `mt_min`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find minimum values along dimensions

**Native result:** `mt_tensor *`.

**Call shape [`mt_min`](../tensor.lm2#L264):**

```lm2
tensor\mint\mt_min(input_input input_axis input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2448)

Source: [mint.h:264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L264) · [mint.h:265](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265) · [mint.h:2448](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2448)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_min](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265)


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

**Call shape [`mt_model_free`](../tensor.lm2#L694):**

```lm2
tensor\mint\mt_model_free(input_model)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3590)

Source: [mint.h:382](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_free](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)


<a id="method-capi_8f68a748d7ba8213"></a>
## `mt_model_get_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model` | `@mt_model` | Loaded model containing the layer graph, tensor storage, and named input/output mappings. † |
| `name` | `const_char_ptr` | Model output name selecting the result tensor to retrieve. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )
```

**Native result:** `mt_tensor *`.

**Call shape [`mt_model_get_output`](../tensor.lm2#L95):**

```lm2
tensor\mint\mt_model_get_output(input_model input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4105)

Source: [mint.h:383](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_get_output](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)


<a id="method-capi_a93e2069b73af6a2"></a>
## `mt_model_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@mt_model`.

```c
static inline mt_model * mt_model_load ( const char * filename )
```

**Native result:** `mt_model *`.

**Call shape [`mt_model_load`](../tensor.lm2#L13):**

```lm2
tensor\mint\mt_model_load(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3570)

Source: [mint.h:381](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_load](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)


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

**Call shape [`mt_model_run`](../tensor.lm2#L121):**

```lm2
tensor\mint\mt_model_run(input_model input_callbak input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:4120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4120)

Source: [mint.h:384](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_run](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)


<a id="method-capi_12add7468f0c2c38"></a>
## `mt_model_set_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `model` | `@mt_model` | Loaded model containing the layer graph, tensor storage, and named input/output mappings. † |
| `name` | `const_char_ptr` | Model input name selecting which input tensor is assigned. † |
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )
```

**Native result:** `void`.

**Call shape [`mt_model_set_input`](../tensor.lm2#L108):**

```lm2
tensor\mint\mt_model_set_input(input_model input_name input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:4172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-4172)

Source: [mint.h:388](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_model_set_input](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)


<a id="method-capi_450a7a5d21c3a3c2"></a>
## `mt_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise multiplication

**Native result:** `mt_tensor *`.

**Call shape [`mt_mul`](../tensor.lm2#L763):**

```lm2
tensor\mint\mt_mul(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2453)

Source: [mint.h:266](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L266) · [mint.h:267](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267) · [mint.h:2453](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2453)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_mul](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267)


<a id="method-capi_f06cb40a7ade7d6a"></a>
## `mt_reduce`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Generic reduce function

**Native result:** `mt_tensor *`.

**Call shape [`mt_reduce`](../tensor.lm2#L384):**

```lm2
tensor\mint\mt_reduce(input_t input_axis input_reduce_op input_init_val input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2675)

Source: [mint.h:268](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L268) · [mint.h:269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269) · [mint.h:2675](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2675)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_reduce](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269)


<a id="method-capi_2fee9d9ad6b51807"></a>
## `mt_relu_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_relu_inplace ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Relu activation function, in-place version.

**Native result:** `void`.

**Call shape [`mt_relu_inplace`](../tensor.lm2#L819):**

```lm2
tensor\mint\mt_relu_inplace(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2719)

Source: [mint.h:271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L271) · [mint.h:272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272) · [mint.h:2719](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2719)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Rectified linear unit](https://en.wikipedia.org/wiki/Rectified_linear_unit) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Activation function](https://en.wikipedia.org/wiki/Activation_function) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_relu_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272)


<a id="method-capi_0adfb184da699e0c"></a>
## `mt_sigmoid_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_sigmoid_inplace ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Sigmoid activation function, in-place version.

**Native result:** `void`.

**Call shape [`mt_sigmoid_inplace`](../tensor.lm2#L830):**

```lm2
tensor\mint\mt_sigmoid_inplace(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2771)

Source: [mint.h:273](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L273) · [mint.h:274](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274) · [mint.h:2771](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2771)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Sigmoid function](https://en.wikipedia.org/wiki/Sigmoid_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_sigmoid_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274)


<a id="method-capi_629e7060c7e095e7"></a>
## `mt_softmax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Tensor dimension along which the concatenation, reduction, normalization, or split operates. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

softmax

**Native result:** `mt_tensor *`.

**Call shape [`mt_softmax`](../tensor.lm2#L178):**

```lm2
tensor\mint\mt_softmax(input_input input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2780)

Source: [mint.h:275](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L275) · [mint.h:276](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276) · [mint.h:2780](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2780)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Softmax function](https://en.wikipedia.org/wiki/Softmax_function) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_softmax](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276)


<a id="method-capi_1fa233b5800a3352"></a>
## `mt_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `b` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise subtraction

**Native result:** `mt_tensor *`.

**Call shape [`mt_sub`](../tensor.lm2#L775):**

```lm2
tensor\mint\mt_sub(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2804)

Source: [mint.h:277](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L277) · [mint.h:278](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278) · [mint.h:2804](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2804)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_sub](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278)


<a id="method-capi_abcf1e70168650a7"></a>
## `mt_sum`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find sum values along dimensions

**Native result:** `mt_tensor *`.

**Call shape [`mt_sum`](../tensor.lm2#L277):**

```lm2
tensor\mint\mt_sum(input_input input_axis input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2809)

Source: [mint.h:279](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L279) · [mint.h:280](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280) · [mint.h:2809](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2809)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_sum](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280)


<a id="method-capi_7b860fe894029519"></a>
## `mt_tensor_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@int` | Array of tensor dimension lengths in storage order. † |
| `ndim` | `int` | Number of tensor dimensions listed in shape. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor without value initialization

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc`](../tensor.lm2#L31):**

```lm2
tensor\mint\mt_tensor_alloc(input_shape input_ndim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3185)

Source: [mint.h:289](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L289) · [mint.h:290](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290) · [mint.h:3185](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3185)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290)


<a id="method-capi_3187fe68c01b575c"></a>
## `mt_tensor_alloc_fill`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor and fill the data with a consant value

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc_fill`](../tensor.lm2#L63):**

```lm2
tensor\mint\mt_tensor_alloc_fill(input_shape input_ndim input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3199)

Source: [mint.h:291](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L291) · [mint.h:292](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292) · [mint.h:3199](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3199)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc_fill](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292)


<a id="method-capi_5b685e55776bfcfb"></a>
## `mt_tensor_alloc_random`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shape` | `@int` | Array of tensor dimension lengths in storage order. † |
| `ndim` | `int` | Number of tensor dimensions listed in shape. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor and fill the data with random values, ranging from 0 to 1

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc_random`](../tensor.lm2#L43):**

```lm2
tensor\mint\mt_tensor_alloc_random(input_shape input_ndim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3217)

Source: [mint.h:295](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L295) · [mint.h:296](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296) · [mint.h:3217](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3217)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc_random](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296)


<a id="method-capi_3f49313fce314214"></a>
## `mt_tensor_alloc_values`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor and fill the data with a specified array of values

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_alloc_values`](../tensor.lm2#L83):**

```lm2
tensor\mint\mt_tensor_alloc_values(input_shape input_ndim input_values)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3208)

Source: [mint.h:293](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L293) · [mint.h:294](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294) · [mint.h:3208](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3208)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_alloc_values](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294)


<a id="method-capi_62bcc0a0d156c544"></a>
## `mt_tensor_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Clone a tensor. The new tensor will manage its own memory region for its data.

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_clone`](../tensor.lm2#L790):**

```lm2
tensor\mint\mt_tensor_clone(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-744)

Source: [mint.h:297](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L297) · [mint.h:299](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299) · [mint.h:744](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L744)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_clone](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299)


<a id="method-capi_8ec8ab463f0558b0"></a>
## `mt_tensor_count_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

**LMX result type:** `int`.

```c
static inline int mt_tensor_count_element ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Get the number of elements of a tensor

**Native result:** `int`.

**Call shape [`mt_tensor_count_element`](../tensor.lm2#L805):**

```lm2
tensor\mint\mt_tensor_count_element(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-748)

Source: [mint.h:300](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L300) · [mint.h:301](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301) · [mint.h:748](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L748)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_count_element](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301)


<a id="method-capi_d3f80f258667dbd9"></a>
## `mt_tensor_debug_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_debug_info ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Helper function to print tensor summary

**Native result:** `void`.

**Call shape [`mt_tensor_debug_info`](../tensor.lm2#L841):**

```lm2
tensor\mint\mt_tensor_debug_info(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3226)

Source: [mint.h:302](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L302) · [mint.h:303](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303) · [mint.h:3226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3226)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_debug_info](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303)


<a id="method-capi_71ba831c07f927f5"></a>
## `mt_tensor_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_free ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Free tensor

**Native result:** `void`.

**Call shape [`mt_tensor_free`](../tensor.lm2#L852):**

```lm2
tensor\mint\mt_tensor_free(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3272)

Source: [mint.h:304](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L304) · [mint.h:305](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305) · [mint.h:3272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3272)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_free](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305)


<a id="method-capi_2e17e0f214a978b2"></a>
## `mt_tensor_load_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `@char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@mt_tensor`.

```c
mt_tensor * mt_tensor_load_image ( char * filename )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Load image as a tensor with shape of CxHxW. C is the number of channel, H is the image height, and W is the image width

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_load_image`](../tensor.lm2#L676):**

```lm2
tensor\mint\mt_tensor_load_image(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3281)

Source: [mint.h:306](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L306) · [mint.h:308](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308) · [mint.h:3281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3281)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_load_image](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308)


<a id="method-capi_545a72391594ef55"></a>
## `mt_tensor_pad`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

This function pads a tensor with up to 4 dimensions.

constant_val: Value for constant padding (unused in reflect mode)

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_pad`](../tensor.lm2#L483):**

```lm2
tensor\mint\mt_tensor_pad(input_t input_pads input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2271)

Source: [mint.h:2264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2264) · [mint.h:310](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310) · [mint.h:2271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2271)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_pad](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310)


<a id="method-capi_eb0c11df479e7466"></a>
## `mt_tensor_permute_dims`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `dims` | `@int` | Array mapping each new dimension to its original dimension index. † |

**LMX result type:** `@mt_tensor`.

```c
static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Main permute function that selects the appropriate implementation

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_permute_dims`](../tensor.lm2#L444):**

```lm2
tensor\mint\mt_tensor_permute_dims(input_t input_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2660)

Source: [mint.h:2659](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2659) · [mint.h:312](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312) · [mint.h:2660](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2660)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_permute_dims](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312)


<a id="method-capi_927be6f2cd9bff60"></a>
## `mt_tensor_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_print ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Print tensor content representation

**Native result:** `void`.

**Call shape [`mt_tensor_print`](../tensor.lm2#L863):**

```lm2
tensor\mint\mt_tensor_print(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3035)

Source: [mint.h:313](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L313) · [mint.h:314](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314) · [mint.h:3035](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3035)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_print](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314)


<a id="method-capi_73d23ad378630020"></a>
## `mt_tensor_reshape_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `new_shape` | `@int` | New dimension lengths describing the same tensor elements. † |
| `new_ndim` | `int` | Number of dimensions in new_shape. † |

```c
static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Reshape tensor in-place. The old and new shape should be compatible.

**Native result:** `void`.

**Call shape [`mt_tensor_reshape_inplace`](../tensor.lm2#L463):**

```lm2
tensor\mint\mt_tensor_reshape_inplace(input_t input_new_shape input_new_ndim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3070)

Source: [mint.h:315](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L315) · [mint.h:316](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316) · [mint.h:3070](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3070)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_reshape_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316)


<a id="method-capi_ad9ec8914531a3dc"></a>
## `mt_tensor_slice`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Tensor slice

**Native result:** `mt_tensor *`.

**Call shape [`mt_tensor_slice`](../tensor.lm2#L509):**

```lm2
tensor\mint\mt_tensor_slice(input_t input_starts input_ends input_axes input_steps input_num_axes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2883)

Source: [mint.h:318](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L318) · [mint.h:319](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319) · [mint.h:2883](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2883)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_slice](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319)


<a id="method-capi_33e9a4129d882ff6"></a>
## `mt_tensor_split`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Split tensor into `n_split` parts

**Native result:** `void`.

**Call shape [`mt_tensor_split`](../tensor.lm2#L407):**

```lm2
tensor\mint\mt_tensor_split(input_t input_axis input_splits input_n_split input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3095)

Source: [mint.h:321](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L321) · [mint.h:322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322) · [mint.h:3095](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3095)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_split](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322)


<a id="method-capi_62863910810296d9"></a>
## `mt_tensor_squeeze_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |

```c
static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Squeeze tensor at given axis

**Native result:** `void`.

**Call shape [`mt_tensor_squeeze_inplace`](../tensor.lm2#L874):**

```lm2
tensor\mint\mt_tensor_squeeze_inplace(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3160)

Source: [mint.h:326](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L326) · [mint.h:327](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327) · [mint.h:3160](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3160)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_squeeze_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327)


<a id="method-capi_2c4717a9147186af"></a>
## `mt_tensor_unsqueeze_inplace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@mt_tensor` | Tensor object describing stored values and their dimensions. † |
| `axis` | `int` | Position at which a new length-one dimension is inserted. † |

```c
static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Unsqueeze at given axis

**Native result:** `void`.

**Call shape [`mt_tensor_unsqueeze_inplace`](../tensor.lm2#L194):**

```lm2
tensor\mint\mt_tensor_unsqueeze_inplace(input_t input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:3152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-3152)

Source: [mint.h:324](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L324) · [mint.h:325](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325) · [mint.h:3152](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3152)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_tensor_unsqueeze_inplace](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325)


<a id="method-capi_3836ad0fea24b776"></a>
## `mt_upsample`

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

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Upsample 4D tensor (NCHW, a batch of images). The scaling mode 0: nearest, 1: bilinear.

**Native result:** `mt_tensor *`.

**Call shape [`mt_upsample`](../tensor.lm2#L160):**

```lm2
tensor\mint\mt_upsample(input_input input_x_scale input_y_scale input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mint.h:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmint%2Fmint.h&lang=en#line-2813)

Source: [mint.h:281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L281) · [mint.h:283](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283) · [mint.h:2813](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2813)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Tensor (machine learning)](https://en.wikipedia.org/wiki/Tensor_%28machine_learning%29) · [Wikipedia: Neural network (machine learning)](https://en.wikipedia.org/wiki/Neural_network_%28machine_learning%29) · [Repository: mint: mt_upsample](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283)
