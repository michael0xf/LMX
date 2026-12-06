# tensors:mint — method reference

Pinned source version: `pinned upstream snapshot 2025-07-19`. License: NOASSERTION.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e7e7b4bb34eabf47"></a>
## `mt_adaptive_avg_pool_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mt_tensor *` | Parameter of the source C declaration. |
| `out_h` | `int` | Parameter of the source C declaration. |
| `out_w` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_adaptive_avg_pool_2d ( mt_tensor * x , int out_h , int out_w )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Adaptive version of average pooling. This typically allows the use of any arbitrary input size to obtain consistent size for the intermediate layer representation.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_adaptive_avg_pool_2d(x := input_x; out_h := input_out_h; out_w := input_out_w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:216](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L216) · [mint.h:219](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L219) · [mint.h:765](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L765)


<a id="method-capi_fc09cdc183d52517"></a>
## `mt_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_add ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise addition

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_add(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:220](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L220) · [mint.h:221](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L221) · [mint.h:1233](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1233)


<a id="method-capi_f23a2c432d8b3834"></a>
## `mt_affine`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mt_tensor *` | Parameter of the source C declaration. |
| `w` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_affine ( mt_tensor * x , mt_tensor * w , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Affine transformation, i.e., matmul(x, w) + b. Tensor b needs to have one dimension with length of matmul result's trailing dimension. The addition operation will broadcast b along matmul(x, w)'s first dimension.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_affine(x := input_x; w := input_w; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:222](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L222) · [mint.h:225](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L225) · [mint.h:1249](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1249)


<a id="method-capi_8766bad795ecbff4"></a>
## `mt_avg_pool_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mt_tensor *` | Parameter of the source C declaration. |
| `kernel_size` | `int` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `pad` | `int *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_avg_pool_2d ( mt_tensor * x , int kernel_size , int stride , int * pad )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Average pooling

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_avg_pool_2d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L226) · [mint.h:227](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L227) · [mint.h:1269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1269)


<a id="method-capi_cb788388ea32c9f6"></a>
## `mt_concat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `inputs` | `mt_tensor * *` | Parameter of the source C declaration. |
| `num_inputs` | `int` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_concat ( mt_tensor * * inputs , int num_inputs , int axis )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Concatenate several tensors at a certain axis

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_concat(inputs := input_inputs; num_inputs := input_num_inputs; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:229](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L229) · [mint.h:230](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L230) · [mint.h:1322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1322)


<a id="method-capi_6a205b43351af0cb"></a>
## `mt_convolve_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mt_tensor *` | Parameter of the source C declaration. |
| `w` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |
| `stride` | `int` | Parameter of the source C declaration. |
| `pads` | `int *` | Parameter of the source C declaration. |
| `dilations` | `int *` | Parameter of the source C declaration. |
| `group` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_convolve_2d ( mt_tensor * x , mt_tensor * w , mt_tensor * b , int stride , int * pads , int * dilations , int group )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Convolution 2d

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_convolve_2d(x := input_x; w := input_w; b := input_b; stride := input_stride; pads := input_pads; dilations := input_dilations; group := input_group)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:231](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L231) · [mint.h:232](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L232) · [mint.h:1520](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1520)


<a id="method-capi_68f8dd7124abbc89"></a>
## `mt_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_div ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise division

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_div(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:235](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L235) · [mint.h:236](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L236) · [mint.h:1689](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1689)


<a id="method-capi_4587ad6c4485d03e"></a>
## `mt_exp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_exp ( mt_tensor * a )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise exponentiation

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_exp(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:237](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L237) · [mint.h:238](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L238) · [mint.h:1694](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1694)


<a id="method-capi_c17d632f5a0cfc8f"></a>
## `mt_global_avg_pool_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_global_avg_pool_2d ( mt_tensor * x )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Pooling by taking average of each channel, reducing each channel's matrix into a single value, i.e., the mean.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_global_avg_pool_2d(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:239](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L239) · [mint.h:241](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L241) · [mint.h:1696](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1696)


<a id="method-capi_790bfbde82b171bc"></a>
## `mt_image_resize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `target_height` | `int` | Parameter of the source C declaration. |
| `target_width` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_image_resize ( mt_tensor * t , int target_height , int target_width )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Resize image to a certain target using bilinear interpolation

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_image_resize(t := input_t; target_height := input_target_height; target_width := input_target_width)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:242](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L242) · [mint.h:243](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L243) · [mint.h:1723](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1723)


<a id="method-capi_1a1fc643fdb3f324"></a>
## `mt_image_standardize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `mu` | `float *` | Parameter of the source C declaration. |
| `std` | `float *` | Parameter of the source C declaration. |

```c
static inline void mt_image_standardize ( mt_tensor * t , float * mu , float * std )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Standardize tensor RGB image. Both mu and std must have 3 elements.

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_image_standardize(t := input_t; mu := input_mu; std := input_std)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:245](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L245) · [mint.h:246](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L246) · [mint.h:1798](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1798)


<a id="method-capi_5ddf7975f330e3f5"></a>
## `mt_instance_normalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `scale` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |
| `epsilon` | `float` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_instance_normalize ( mt_tensor * t , mt_tensor * scale , mt_tensor * b , float epsilon )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Perform instance normalization

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_instance_normalize(t := input_t; scale := input_scale; b := input_b; epsilon := input_epsilon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:247](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L247) · [mint.h:248](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L248) · [mint.h:1812](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1812)


<a id="method-capi_ec3cfd4dd518c4ef"></a>
## `mt_layer_debug_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `l` | `mt_layer *` | Parameter of the source C declaration. |

```c
static inline void mt_layer_debug_info ( mt_layer * l )
```

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_layer_debug_info(l := input_l)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:392](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L392)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d1b16293d2ef2f6"></a>
## `mt_layer_kind_to_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `kind` | `mt_layer_kind` | Parameter of the source C declaration. |

```c
static inline const char * mt_layer_kind_to_string ( mt_layer_kind kind )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
tensor\mint\mt_layer_kind_to_string(kind := input_kind)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:391](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L391)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c8d1033dfe4b583"></a>
## `mt_leaky_relu_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `alpha` | `float` | Parameter of the source C declaration. |

```c
static inline void mt_leaky_relu_inplace ( mt_tensor * t , float alpha )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Leaky relu

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_leaky_relu_inplace(t := input_t; alpha := input_alpha)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:250](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L250) · [mint.h:251](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L251) · [mint.h:1869](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1869)


<a id="method-capi_b29a051fc5257f8b"></a>
## `mt_local_response_norm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `alpha` | `float` | Parameter of the source C declaration. |
| `beta` | `float` | Parameter of the source C declaration. |
| `k` | `float` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_local_response_norm ( mt_tensor * t , int size , float alpha , float beta , float k )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Local response norm, as introduced in AlexNet paper

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_local_response_norm(t := input_t; size := input_size; alpha := input_alpha; beta := input_beta; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:252](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L252) · [mint.h:253](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L253) · [mint.h:1875](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L1875)


<a id="method-capi_0a4443a4477ca02f"></a>
## `mt_matmul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_matmul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Matrix multiplication. Both a and b must have 2 dimensions.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_matmul(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:255](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L255) · [mint.h:256](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L256) · [mint.h:2171](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2171)


<a id="method-capi_e14346718031e20b"></a>
## `mt_max`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `keep_dims` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_max ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find maximum values along dimensions

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_max(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:260](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L260) · [mint.h:261](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L261) · [mint.h:2429](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2429)


<a id="method-capi_d437989e58b19361"></a>
## `mt_maxpool_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mt_tensor *` | Input tensor in NCHW format (Batch, Channels, Height, Width) |
| `kernel_size` | `int` | Size of the pooling window (assumed square) |
| `stride` | `int` | Step size of the kernel |
| `pads` | `int *` | Array of padding values [pad_top, pad_left, pad_bottom, pad_right] |

```c
static inline mt_tensor * mt_maxpool_2d ( mt_tensor * x , int kernel_size , int stride , int * pads )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

This function performs 2D max pooling on a 4D input tensor (NCHW format). It slides a kernel over the input, selecting the maximum value in each of the window.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_maxpool_2d(x := input_x; kernel_size := input_kernel_size; stride := input_stride; pads := input_pads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:2195](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2195) · [mint.h:258](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L258) · [mint.h:2204](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2204)


<a id="method-capi_51a4568d2922a976"></a>
## `mt_mean`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `keep_dims` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_mean ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find mean values along dimensions

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_mean(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:262](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L262) · [mint.h:263](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L263) · [mint.h:2433](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2433)


<a id="method-capi_955e8c53bd63686b"></a>
## `mt_min`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `keep_dims` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_min ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find minimum values along dimensions

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_min(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L264) · [mint.h:265](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L265) · [mint.h:2448](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2448)


<a id="method-capi_84fa6a45c30c06f6"></a>
## `mt_model_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `model` | `mt_model *` | Parameter of the source C declaration. |

```c
static inline void mt_model_free ( mt_model * model )
```

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_model_free(model := input_model)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:382](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L382)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f68a748d7ba8213"></a>
## `mt_model_get_output`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `model` | `mt_model *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_model_get_output ( mt_model * model , const char * name )
```

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_model_get_output(model := input_model; name := input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:383](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L383)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a93e2069b73af6a2"></a>
## `mt_model_load`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |

```c
static inline mt_model * mt_model_load ( const char * filename )
```

**Native result:** `mt_model *`.

**Call shape:**

```lm2
tensor\mint\mt_model_load(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:381](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L381)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_40288704a13c54d4"></a>
## `mt_model_run`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `model` | `mt_model *` | Parameter of the source C declaration. |
| `callbak` | `void ( * ) ( int layer_index , int layer_count , void * data )` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |

```c
static inline void mt_model_run ( mt_model * model , void ( * callbak ) ( int layer_index , int layer_count , void * data ) , void * data )
```

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_model_run(model := input_model; callbak := input_callbak; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:384](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L384)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12add7468f0c2c38"></a>
## `mt_model_set_input`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `model` | `mt_model *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_model_set_input ( mt_model * model , const char * name , mt_tensor * t )
```

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_model_set_input(model := input_model; name := input_name; t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:388](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L388)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_450a7a5d21c3a3c2"></a>
## `mt_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_mul ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise multiplication

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_mul(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:266](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L266) · [mint.h:267](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L267) · [mint.h:2453](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2453)


<a id="method-capi_f06cb40a7ade7d6a"></a>
## `mt_reduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `reduce_op` | `mt_reduce_func` | Parameter of the source C declaration. |
| `init_val` | `float` | Parameter of the source C declaration. |
| `keep_dims` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_reduce ( mt_tensor * t , int axis , mt_reduce_func reduce_op , float init_val , int keep_dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Generic reduce function

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_reduce(t := input_t; axis := input_axis; reduce_op := input_reduce_op; init_val := input_init_val; keep_dims := input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:268](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L268) · [mint.h:269](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L269) · [mint.h:2675](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2675)


<a id="method-capi_2fee9d9ad6b51807"></a>
## `mt_relu_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_relu_inplace ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Relu activation function, in-place version.

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_relu_inplace(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L271) · [mint.h:272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L272) · [mint.h:2719](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2719)


<a id="method-capi_0adfb184da699e0c"></a>
## `mt_sigmoid_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_sigmoid_inplace ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Sigmoid activation function, in-place version.

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_sigmoid_inplace(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:273](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L273) · [mint.h:274](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L274) · [mint.h:2771](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2771)


<a id="method-capi_629e7060c7e095e7"></a>
## `mt_softmax`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_softmax ( mt_tensor * input , int axis )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

softmax

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_softmax(input := input_input; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:275](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L275) · [mint.h:276](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L276) · [mint.h:2780](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2780)


<a id="method-capi_1fa233b5800a3352"></a>
## `mt_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mt_tensor *` | Parameter of the source C declaration. |
| `b` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_sub ( mt_tensor * a , mt_tensor * b )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Element-wise subtraction

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_sub(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:277](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L277) · [mint.h:278](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L278) · [mint.h:2804](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2804)


<a id="method-capi_abcf1e70168650a7"></a>
## `mt_sum`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `keep_dims` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_sum ( mt_tensor * input , int axis , int keep_dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Find sum values along dimensions

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_sum(input := input_input; axis := input_axis; keep_dims := input_keep_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:279](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L279) · [mint.h:280](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L280) · [mint.h:2809](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2809)


<a id="method-capi_7b860fe894029519"></a>
## `mt_tensor_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `shape` | `int *` | Parameter of the source C declaration. |
| `ndim` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_alloc ( int * shape , int ndim )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor without value initialization

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_alloc(shape := input_shape; ndim := input_ndim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:289](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L289) · [mint.h:290](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L290) · [mint.h:3185](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3185)


<a id="method-capi_3187fe68c01b575c"></a>
## `mt_tensor_alloc_fill`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `shape` | `int *` | Parameter of the source C declaration. |
| `ndim` | `int` | Parameter of the source C declaration. |
| `value` | `float` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_alloc_fill ( int * shape , int ndim , float value )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor and fill the data with a consant value

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_alloc_fill(shape := input_shape; ndim := input_ndim; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:291](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L291) · [mint.h:292](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L292) · [mint.h:3199](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3199)


<a id="method-capi_5b685e55776bfcfb"></a>
## `mt_tensor_alloc_random`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `shape` | `int *` | Parameter of the source C declaration. |
| `ndim` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_alloc_random ( int * shape , int ndim )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor and fill the data with random values, ranging from 0 to 1

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_alloc_random(shape := input_shape; ndim := input_ndim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:295](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L295) · [mint.h:296](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L296) · [mint.h:3217](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3217)


<a id="method-capi_3f49313fce314214"></a>
## `mt_tensor_alloc_values`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `shape` | `int *` | Parameter of the source C declaration. |
| `ndim` | `int` | Parameter of the source C declaration. |
| `values` | `float *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_alloc_values ( int * shape , int ndim , float * values )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Allocate tensor and fill the data with a specified array of values

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_alloc_values(shape := input_shape; ndim := input_ndim; values := input_values)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:293](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L293) · [mint.h:294](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L294) · [mint.h:3208](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3208)


<a id="method-capi_62bcc0a0d156c544"></a>
## `mt_tensor_clone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_clone ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Clone a tensor. The new tensor will manage its own memory region for its data.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_clone(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:297](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L297) · [mint.h:299](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L299) · [mint.h:744](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L744)


<a id="method-capi_8ec8ab463f0558b0"></a>
## `mt_tensor_count_element`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline int mt_tensor_count_element ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Get the number of elements of a tensor

**Native result:** `int`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_count_element(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:300](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L300) · [mint.h:301](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L301) · [mint.h:748](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L748)


<a id="method-capi_d3f80f258667dbd9"></a>
## `mt_tensor_debug_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_debug_info ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Helper function to print tensor summary

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_debug_info(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:302](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L302) · [mint.h:303](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L303) · [mint.h:3226](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3226)


<a id="method-capi_71ba831c07f927f5"></a>
## `mt_tensor_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_free ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Free tensor

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_free(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:304](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L304) · [mint.h:305](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L305) · [mint.h:3272](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3272)


<a id="method-capi_2e17e0f214a978b2"></a>
## `mt_tensor_load_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `char *` | Parameter of the source C declaration. |

```c
mt_tensor * mt_tensor_load_image ( char * filename )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Load image as a tensor with shape of CxHxW. C is the number of channel, H is the image height, and W is the image width

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_load_image(filename := input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:306](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L306) · [mint.h:308](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L308) · [mint.h:3281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3281)


<a id="method-capi_545a72391594ef55"></a>
## `mt_tensor_pad`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Input tensor to be padded |
| `pads` | `int *` | Array specifying padding for each dimension (before and after) |
| `mode` | `mt_pad_mode` | Padding mode (only MT_PAD_REFLECT is implemented for now) |

```c
static inline mt_tensor * mt_tensor_pad ( mt_tensor * t , int * pads , mt_pad_mode mode )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

This function pads a tensor with up to 4 dimensions.

constant_val: Value for constant padding (unused in reflect mode)

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_pad(t := input_t; pads := input_pads; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:2264](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2264) · [mint.h:310](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L310) · [mint.h:2271](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2271)


<a id="method-capi_eb0c11df479e7466"></a>
## `mt_tensor_permute_dims`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `dims` | `int *` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_permute_dims ( mt_tensor * t , int * dims )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Main permute function that selects the appropriate implementation

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_permute_dims(t := input_t; dims := input_dims)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:2659](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2659) · [mint.h:312](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L312) · [mint.h:2660](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2660)


<a id="method-capi_927be6f2cd9bff60"></a>
## `mt_tensor_print`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_print ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Print tensor content representation

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_print(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:313](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L313) · [mint.h:314](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L314) · [mint.h:3035](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3035)


<a id="method-capi_73d23ad378630020"></a>
## `mt_tensor_reshape_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `new_shape` | `int *` | Parameter of the source C declaration. |
| `new_ndim` | `int` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_reshape_inplace ( mt_tensor * t , int * new_shape , int new_ndim )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Reshape tensor in-place. The old and new shape should be compatible.

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_reshape_inplace(t := input_t; new_shape := input_new_shape; new_ndim := input_new_ndim)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:315](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L315) · [mint.h:316](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L316) · [mint.h:3070](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3070)


<a id="method-capi_ad9ec8914531a3dc"></a>
## `mt_tensor_slice`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `starts` | `int *` | Parameter of the source C declaration. |
| `ends` | `int *` | Parameter of the source C declaration. |
| `axes` | `int *` | Parameter of the source C declaration. |
| `steps` | `int *` | Parameter of the source C declaration. |
| `num_axes` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_tensor_slice ( mt_tensor * t , int * starts , int * ends , int * axes , int * steps , int num_axes )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Tensor slice

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_slice(t := input_t; starts := input_starts; ends := input_ends; axes := input_axes; steps := input_steps; num_axes := input_num_axes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:318](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L318) · [mint.h:319](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L319) · [mint.h:2883](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2883)


<a id="method-capi_33e9a4129d882ff6"></a>
## `mt_tensor_split`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |
| `splits` | `int *` | Parameter of the source C declaration. |
| `n_split` | `int` | Parameter of the source C declaration. |
| `out` | `mt_tensor * *` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_split ( mt_tensor * t , int axis , int * splits , int n_split , mt_tensor * * out )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Split tensor into `n_split` parts

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_split(t := input_t; axis := input_axis; splits := input_splits; n_split := input_n_split; out := input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:321](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L321) · [mint.h:322](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L322) · [mint.h:3095](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3095)


<a id="method-capi_62863910810296d9"></a>
## `mt_tensor_squeeze_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_squeeze_inplace ( mt_tensor * t )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Squeeze tensor at given axis

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_squeeze_inplace(t := input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:326](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L326) · [mint.h:327](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L327) · [mint.h:3160](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3160)


<a id="method-capi_2c4717a9147186af"></a>
## `mt_tensor_unsqueeze_inplace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `t` | `mt_tensor *` | Parameter of the source C declaration. |
| `axis` | `int` | Parameter of the source C declaration. |

```c
static inline void mt_tensor_unsqueeze_inplace ( mt_tensor * t , int axis )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Unsqueeze at given axis

**Native result:** `void`.

**Call shape:**

```lm2
tensor\mint\mt_tensor_unsqueeze_inplace(t := input_t; axis := input_axis)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:324](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L324) · [mint.h:325](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L325) · [mint.h:3152](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L3152)


<a id="method-capi_3836ad0fea24b776"></a>
## `mt_upsample`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `mt_tensor *` | Parameter of the source C declaration. |
| `x_scale` | `float` | Parameter of the source C declaration. |
| `y_scale` | `float` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |

```c
static inline mt_tensor * mt_upsample ( mt_tensor * input , float x_scale , float y_scale , int mode )
```

**Native build profile:**

- Use the reviewed generated mint.h view from LMX::mint with LMX_MINT_TENSORS_ONLY=1 and the retained default mt_float=float profile.
- Provide MT_IMPLEMENTATION in one compatible native translation unit; the selected methods must use that implementation/linkage (MTDEF defaults to static inline). LMX::mint is an INTERFACE target, not a compiled library.

Upsample 4D tensor (NCHW, a batch of images). The scaling mode 0: nearest, 1: bilinear.

**Native result:** `mt_tensor *`.

**Call shape:**

```lm2
tensor\mint\mt_upsample(input := input_input; x_scale := input_x_scale; y_scale := input_y_scale; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mint.h:281](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L281) · [mint.h:283](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L283) · [mint.h:2813](https://github.com/ariaghora/mint/blob/8002e1adf8cfbe3b1886b8b69b924a768e3a9705/mint.h#L2813)
