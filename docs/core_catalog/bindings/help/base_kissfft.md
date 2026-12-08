# base:kissfft — method reference

Pinned source version: `131.1.0`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_99508543c44899a0"></a>
## `kfc_cleanup`

### Arguments

No arguments.

```c
void KISS_FFT_API kfc_cleanup ( void )
```

free all cached objects

**Native result:** `void`.

**Call shape [`kfc_cleanup`](../math.lm2#L40539):**

```lm2
math\transform\kissfft\kfc_cleanup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kfc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-63)

Source: [kfc.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L47) · [kfc.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L48)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_efbe456a765fdfa1"></a>
## `kfc_fft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `fin` | `@const_kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kfc_fft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

forward complex FFT

**Native result:** `void`.

**Call shape [`kfc_fft`](../math.lm2#L40421):**

```lm2
math\transform\kissfft\kfc_fft(input_nfft input_fin input_fout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kfc.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-75)

Source: [kfc.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L42) · [kfc.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4d486dcd91cde067"></a>
## `kfc_ifft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `fin` | `@const_kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kfc_ifft ( int nfft , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

reverse complex FFT

**Native result:** `void`.

**Call shape [`kfc_ifft`](../math.lm2#L40429):**

```lm2
math\transform\kissfft\kfc_ifft(input_nfft input_fin input_fout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kfc.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkfc.c&lang=en#line-80)

Source: [kfc.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L44) · [kfc.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kfc.h#L45)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_fe71bec71a4ba0fb"></a>
## `kiss_fft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `fin` | `@const_kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kiss_fft ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

kiss_fft(cfg,in_out_buf)

Perform an FFT on a complex input buffer.
for a forward FFT,
fin should be  f[0] , f[1] , ... ,f[nfft-1]
fout will be   F[0] , F[1] , ... ,F[nfft-1]
Note that each element is complex and can be accessed like
f[k].r and f[k].i

**Native result:** `void`.

**Call shape [`kiss_fft`](../math.lm2#L40443):**

```lm2
math\transform\kissfft\kiss_fft(input_cfg input_fin input_fout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fft.c:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-397)

Source: [kiss_fft.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L119) · [kiss_fft.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L129)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_8318dc5908d4364d"></a>
## `kiss_fft_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fft_cfg`.

```c
kiss_fft_cfg KISS_FFT_API kiss_fft_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )
```

kiss_fft_alloc

Initialize a FFT (or IFFT) algorithm's cfg/state buffer.

typical usage:      kiss_fft_cfg mycfg=kiss_fft_alloc(1024,0,NULL,NULL);

The return value from fft_alloc is a cfg buffer used internally
by the fft routine or NULL.

If lenmem is NULL, then kiss_fft_alloc will allocate a cfg buffer using malloc.
The returned value should be free()d when done to avoid memory leaks.

The state can be placed in a user supplied buffer 'mem':
If lenmem is not NULL and mem is not NULL and *lenmem is large enough,
then the function places the cfg in mem and the size used in *lenmem
and returns mem.

If lenmem is not NULL and ( mem is NULL or *lenmem is not large enough),
then the function returns NULL and places the minimum cfg
buffer size in *lenmem.

User-callable function to allocate all necessary storage space for the fft.

The return value is a contiguous block of memory, allocated with malloc.  As such,
It can be freed with free(), rather than a kiss_fft-specific function.

**Native result:** `kiss_fft_cfg`.

**Call shape [`kiss_fft_alloc`](../math.lm2#L40392):**

```lm2
math\transform\kissfft\kiss_fft_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fft.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-337)

Source: [kiss_fft.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.c#L330) · [kiss_fft.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L94) · [kiss_fft.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L117)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_6b5e51bf4cb6ae9f"></a>
## `kiss_fft_cleanup`

### Arguments

No arguments.

```c
void KISS_FFT_API kiss_fft_cleanup ( void )
```

Cleans up some memory that gets managed internally. Not necessary to call, but it might clean up your compiler output to call this before you exit.

**Native result:** `void`.

**Call shape [`kiss_fft_cleanup`](../math.lm2#L40546):**

```lm2
math\transform\kissfft\kiss_fft_cleanup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [kiss_fft.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-403)

Source: [kiss_fft.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L140) · [kiss_fft.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L144)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4488a19c73e22051"></a>
## `kiss_fft_next_fast_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | Minimum transform length; the result is the next length having only factors 2, 3 and 5. † |

**LMX result type:** `int`.

```c
int KISS_FFT_API kiss_fft_next_fast_size ( int n )
```

Returns the smallest integer k, such that k>=n and k has only "fast" factors (2,3,5)

**Native result:** `int`.

**LMX example:**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(17)
```

Source-grounded example from the component help. Expected result: 18. Execution: NOT_RUN.

**Call shape [`kiss_fft_next_fast_size`](../math.lm2#L40280):**

```lm2
math\transform\kissfft\kiss_fft_next_fast_size(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fft.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-408)

Source: [kiss_fft.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L147) · [kiss_fft.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L150)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_55a4d7c587d73fca"></a>
## `kiss_fft_stride`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fft_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `fin` | `@const_kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |
| `fin_stride` | `int` | Distance between successive input samples, measured in complex elements. † |

```c
void KISS_FFT_API kiss_fft_stride ( kiss_fft_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout , int fin_stride )
```

A more generic version of the above function. It reads its input from every Nth sample.

**Native result:** `void`.

**Call shape [`kiss_fft_stride`](../math.lm2#L40459):**

```lm2
math\transform\kissfft\kiss_fft_stride(input_cfg input_fin input_fout input_fin_stride)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fft.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fft.c&lang=en#line-371)

Source: [kiss_fft.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L131) · [kiss_fft.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fft.h#L134)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_c4861bb39d1b570d"></a>
## `kiss_fftnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftnd_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `fin` | `@const_kiss_fft_cpx` | Input array of complex Fourier-transform samples. † |
| `fout` | `@kiss_fft_cpx` | Destination array for the transformed complex samples. † |

```c
void KISS_FFT_API kiss_fftnd ( kiss_fftnd_cfg cfg , const kiss_fft_cpx * fin , kiss_fft_cpx * fout )
```

This works by tackling one dimension at a time.

In effect,
Each stage starts out by reshaping the matrix into a DixSi 2d matrix.
A Di-sized fft is taken of each column, transposing the matrix as it goes.

Here's a 3-d example:
Take a 2x3x4 matrix, laid out in memory as a contiguous buffer
[ [ [ a b c d ] [ e f g h ] [ i j k l ] ]
[ [ m n o p ] [ q r s t ] [ u v w x ] ] ]

Stage 0 ( D=2): treat the buffer as a 2x12 matrix
[ [a b ... k l]
[m n ... w x] ]

FFT each column with size 2.
Transpose the matrix at the same time using kiss_fft_stride.

[ [ a+m a-m ]
[ b+n b-n]
...
[ k+w k-w ]
[ l+x l-x ] ]

Note fft([x y]) == [x+y x-y]

Stage 1 ( D=3) treats the buffer (the output of stage D=2) as an 3x8 matrix,
[ [ a+m a-m b+n b-n c+o c-o d+p d-p ]
[ e+q e-q f+r f-r g+s g-s h+t h-t ]
[ i+u i-u j+v j-v k+w k-w l+x l-x ] ]

And perform FFTs (size=3) on each of the columns as above, transposing
the matrix as it goes.  The output of stage 1 is
(Legend: ap = [ a+m e+q i+u ]
am = [ a-m e-q i-u ] )

[ [ sum(ap) fft(ap)[0] fft(ap)[1] ]
[ sum(am) fft(am)[0] fft(am)[1] ]
[ sum(bp) fft(bp)[0] fft(bp)[1] ]
[ sum(bm) fft(bm)[0] fft(bm)[1] ]
[ sum(cp) fft(cp)[0] fft(cp)[1] ]
[ sum(cm) fft(cm)[0] fft(cm)[1] ]
[ sum(dp) fft(dp)[0] fft(dp)[1] ]
[ sum(dm) fft(dm)[0] fft(dm)[1] ]  ]

Stage 2 ( D=4) treats this buffer as a 4*6 matrix,
[ [ sum(ap) fft(ap)[0] fft(ap)[1] sum(am) fft(am)[0] fft(am)[1] ]
[ sum(bp) fft(bp)[0] fft(bp)[1] sum(bm) fft(bm)[0] fft(bm)[1] ]
[ sum(cp) fft(cp)[0] fft(cp)[1] sum(cm) fft(cm)[0] fft(cm)[1] ]
[ sum(dp) fft(dp)[0] fft(dp)[1] sum(dm) fft(dm)[0] fft(dm)[1] ]  ]

Then FFTs each column, transposing as it goes.

The resulting matrix is the 3d FFT of the 2x3x4 input matrix.

Note as a sanity check that the first element of the final
stage's output (DC term) is
sum( [ sum(ap) sum(bp) sum(cp) sum(dp) ] )
, i.e. the summation of all 24 input elements.

**Native result:** `void`.

**Call shape [`kiss_fftnd`](../math.lm2#L40473):**

```lm2
math\transform\kissfft\kiss_fftnd(input_cfg input_fin input_fout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftnd.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-156)

Source: [kiss_fftnd.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.c#L94) · [kiss_fftnd.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L21)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_e00b29335be3d451"></a>
## `kiss_fftnd_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dims` | `const_int_ptr` | Array of transform lengths, one length for each of the ndims axes. † |
| `ndims` | `int` | Number of entries in `dims`. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fftnd_cfg`.

```c
kiss_fftnd_cfg KISS_FFT_API kiss_fftnd_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fftnd_cfg`.

**Call shape [`kiss_fftnd_alloc`](../math.lm2#L40358):**

```lm2
math\transform\kissfft\kiss_fftnd_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftnd.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftnd.c&lang=en#line-20)

Source: [kiss_fftnd.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftnd.h#L20)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4ca8e1bfccf3006f"></a>
## `kiss_fftndr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `timedata` | `@const_kiss_fft_scalar` | Input real samples in the time/spatial domain. † |
| `freqdata` | `@kiss_fft_cpx` | Output complex spectrum of the real input transform. † |

```c
void KISS_FFT_API kiss_fftndr ( kiss_fftndr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

dims[0] must be even

If you don't care to allocate space, use mem = lenmem = NULL

**Native result:** `void`.

**Call shape [`kiss_fftndr`](../math.lm2#L40502):**

```lm2
math\transform\kissfft\kiss_fftndr(input_cfg input_timedata input_freqdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftndr.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-74)

Source: [kiss_fftndr.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L24) · [kiss_fftndr.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L31)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_853c2de1df470a8e"></a>
## `kiss_fftndr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dims` | `const_int_ptr` | Array of transform lengths, one length for each of the ndims axes. † |
| `ndims` | `int` | Number of entries in `dims`. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fftndr_cfg`.

```c
kiss_fftndr_cfg KISS_FFT_API kiss_fftndr_alloc ( const int * dims , int ndims , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fftndr_cfg`.

**Call shape [`kiss_fftndr_alloc`](../math.lm2#L40375):**

```lm2
math\transform\kissfft\kiss_fftndr_alloc(input_dims input_ndims input_inverse_fft input_mem input_lenmem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftndr.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-30)

Source: [kiss_fftndr.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L23)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_4214401cc8fa50ce"></a>
## `kiss_fftndri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftndr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `freqdata` | `@const_kiss_fft_cpx` | Input complex spectrum for the inverse real transform. † |
| `timedata` | `@kiss_fft_scalar` | Destination real samples reconstructed by the inverse transform. † |

```c
void KISS_FFT_API kiss_fftndri ( kiss_fftndr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

input timedata has dims[0] X dims[1] X ... X dims[ndims-1] scalar points output freqdata has dims[0] X dims[1] X ... X dims[ndims-1]/2+1 complex points

**Native result:** `void`.

**Call shape [`kiss_fftndri`](../math.lm2#L40488):**

```lm2
math\transform\kissfft\kiss_fftndri(input_cfg input_freqdata input_timedata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftndr.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftndr.c&lang=en#line-100)

Source: [kiss_fftndr.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L35) · [kiss_fftndr.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftndr.h#L40)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_a3e765d3dfc10e81"></a>
## `kiss_fftr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `timedata` | `@const_kiss_fft_scalar` | Input real samples in the time/spatial domain. † |
| `freqdata` | `@kiss_fft_cpx` | Output complex spectrum of the real input transform. † |

```c
void KISS_FFT_API kiss_fftr ( kiss_fftr_cfg cfg , const kiss_fft_scalar * timedata , kiss_fft_cpx * freqdata )
```

nfft must be even

If you don't care to allocate space, use mem = lenmem = NULL

**Native result:** `void`.

**Call shape [`kiss_fftr`](../math.lm2#L40530):**

```lm2
math\transform\kissfft\kiss_fftr(input_cfg input_timedata input_freqdata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftr.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-63)

Source: [kiss_fftr.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L30) · [kiss_fftr.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_1bd7eeaf6e1b9b01"></a>
## `kiss_fftr_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nfft` | `int` | Number of sample points in the one-dimensional Fourier transform. † |
| `inverse_fft` | `int` | Nonzero selects an inverse Fourier transform; zero selects the forward transform. † |
| `mem` | `@` | Optional caller-supplied storage for the transform configuration, used together with lenmem. † |
| `lenmem` | `@size_t` | Optional in/out configuration-buffer size in bytes: supplied capacity on entry and required/used size on return. † |

**LMX result type:** `kiss_fftr_cfg`.

```c
kiss_fftr_cfg KISS_FFT_API kiss_fftr_alloc ( int nfft , int inverse_fft , void * mem , size_t * lenmem )
```

**Native result:** `kiss_fftr_cfg`.

**Call shape [`kiss_fftr_alloc`](../math.lm2#L40407):**

```lm2
math\transform\kissfft\kiss_fftr_alloc(input_nfft input_inverse_fft input_mem input_lenmem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftr.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-21)

Source: [kiss_fftr.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L29)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)


<a id="method-capi_f184bbf783bbdf1e"></a>
## `kiss_fftri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cfg` | `kiss_fftr_cfg` | Prepared FFT configuration containing the transform dimensions, direction and precomputed twiddle factors. † |
| `freqdata` | `@const_kiss_fft_cpx` | Input complex spectrum for the inverse real transform. † |
| `timedata` | `@kiss_fft_scalar` | Destination real samples reconstructed by the inverse transform. † |

```c
void KISS_FFT_API kiss_fftri ( kiss_fftr_cfg cfg , const kiss_fft_cpx * freqdata , kiss_fft_scalar * timedata )
```

input timedata has nfft scalar points output freqdata has nfft/2+1 complex points

**Native result:** `void`.

**Call shape [`kiss_fftri`](../math.lm2#L40516):**

```lm2
math\transform\kissfft\kiss_fftri(input_cfg input_freqdata input_timedata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [kiss_fftr.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkissfft%2Fkiss_fftr.c&lang=en#line-119)

Source: [kiss_fftr.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L38) · [kiss_fftr.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/kissfft/kiss_fftr.h#L43)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Fast Fourier transform](https://en.wikipedia.org/wiki/Fast_Fourier_transform) · [Repository: kissfft](https://github.com/mborgerding/kissfft)
