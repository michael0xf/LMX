# base:sobol — method reference

Pinned source version: `upstream-snapshot-2026-11-25`. License: MIT.

<a id="example"></a>
## LMX example · `lmx_sobol_i4_bit_hi1`

How many binary digits are needed for 1024? Positions start at 1 for the least significant bit.

```lm2
BitWidth:
    return: int
    run:
        int: number := 1024
        return: random\sobol\lmx_sobol_i4_bit_hi1(number)
```

Since 1024 is two to the tenth power, the highest set bit is in position 11. Zero gives 0.

[`lmx_sobol_i4_bit_hi1`](#method-capi_e2f2b23ce8df5e52)

## Practical examples

- [The first Sobol sampling points](#scenario-more_science_sobol_square_samples)

## Function examples

[`lmx_sobol_i4_sobol_generate`](#worked-capi_eaecd999e5c8238f)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e2f2b23ce8df5e52"></a>
## `lmx_sobol_i4_bit_hi1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the integer to be measured. N should be nonnegative. If N is nonpositive, I4_BIT_HI1 will always be 0. |

**LMX result type:** `int`.

```c
int lmx_sobol_i4_bit_hi1 ( int n )
```

**Native result:** `int`.

**LMX example:**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(1024)
```

Expected result — `11`.

**Call shape [`lmx_sobol_i4_bit_hi1`](../random.lm2#L3308):**

```lm2
random\sobol\lmx_sobol_i4_bit_hi1(input_n)
```

**C implementation:** [sobol_c99.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-36)

Source: [lmx_sobol.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-8) · [LMX adapter: random.lm2:3302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3302) · [sobol_c99.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-84)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4293619bb2990ed0"></a>
## `lmx_sobol_i4_bit_lo0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | [in] the integer to be measured. N should be nonnegative. |

**LMX result type:** `int`.

```c
int lmx_sobol_i4_bit_lo0 ( int n )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i4_bit_lo0`](../random.lm2#L3313):**

```lm2
random\sobol\lmx_sobol_i4_bit_lo0(input_n)
```

**C implementation:** [sobol_c99.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-105)

Source: [lmx_sobol.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-9) · [LMX adapter: random.lm2:3302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3302) · [sobol_c99.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-153)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_21a3a5887bf50a42"></a>
## `lmx_sobol_i4_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | Dimension of each point in the Sobol low-discrepancy sequence. † |
| `seed` | `@int` | Sequence index of the requested Sobol point, updated for the next call; this is not a random-generator seed. † |
| `quasi` | `@[]float` | Output coordinates of the Sobol point, with dim_num components. † |

```c
void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sobol_i4_sobol`](../random.lm2#L3385):**

```lm2
random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
```

**C implementation:** [sobol_c99.c:28523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28523)

Source: [lmx_sobol.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-10) · [LMX adapter: random.lm2:3376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3376)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

<a id="scenario-more_science_sobol_square_samples"></a>
**The first Sobol sampling points**

Generate four two-dimensional Sobol points for reproducible sampling of the unit square. Starting at index 0 includes the origin.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/random.lm2"

SobolSquareSamples:
    return: int
    run:
        int: seed := 0
        [2]float: point
        [8]float: expected := [0, 0, 0.5, 0.5, 0.75, 0.25, 0.25, 0.75]
        int: i := 0
        while: i < 4
            random\lmx_sobol_i4_sobol(2 @seed @point[0])
            Standard\assert(point[0] = expected[2 * i] && point[1] = expected[2 * i + 1])
            i := i + 1
        Standard\assert(seed = 4)
        Standard\puts("Sobol points = (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75)")
        return: 0
```

The sequence starts at (0,0), (0.5,0.5), (0.75,0.25), and (0.25,0.75); the next point index is 4.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.lm3&lang=en&ref=main#line-1)


<a id="method-capi_eaecd999e5c8238f"></a>
## `lmx_sobol_i4_sobol_generate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of coordinates per generated Sobol point. † |
| `n` | `int` | Number of Sobol points to generate. † |
| `skip` | `int` | Number of initial Sobol points to skip before generating the batch. † |

**LMX result type:** `@float`.

```c
float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )
```

**Native result:** `float *`.

**Call shape [`lmx_sobol_i4_sobol_generate`](../random.lm2#L3298):**

```lm2
random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
```

<a id="worked-capi_eaecd999e5c8238f"></a>
**LMX example · `lmx_sobol_i4_sobol_generate`**

Save the address returned by `lmx_sobol_i4_sobol_generate` and check it before accessing the data.

```lm2
@float: address := random\sobol\lmx_sobol_i4_sobol_generate(m n skip)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [sobol_c99.c:28537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28537)

Source: [lmx_sobol.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-11) · [LMX adapter: random.lm2:3291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3291)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1bb9e7eb8ef21eb4"></a>
## `lmx_sobol_i4_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `int` | [in] the limits of the interval. (argument 1 of the source group `a, b`). |
| `c` | `int` | [in] the limits of the interval. (argument 2 of the source group `a, b`). |
| `seed` | `@int` | [in,out] the "seed" value, which should NOT be 0. On output, SEED has been updated. |

**LMX result type:** `int`.

```c
int lmx_sobol_i4_uniform ( int b , int c , int * seed )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i4_uniform`](../random.lm2#L3371):**

```lm2
random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
```

**C implementation:** [sobol_c99.c:13893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13893)

Source: [lmx_sobol.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-12) · [LMX adapter: random.lm2:3363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3363) · [sobol_c99.c:13944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13944) · [sobol_c99.c:13946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13946)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_4bf5803722066863"></a>
## `lmx_sobol_i8_bit_hi1`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `longlong` | Integer whose highest set bit or lowest clear bit is located. † |

**LMX result type:** `int`.

```c
int lmx_sobol_i8_bit_hi1 ( long long int n )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i8_bit_hi1`](../random.lm2#L3339):**

```lm2
random\sobol\lmx_sobol_i8_bit_hi1(input_n)
```

**C implementation:** [sobol_c99.c:13991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13991)

Source: [lmx_sobol.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-14) · [LMX adapter: random.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3334)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_6aec9f78144493d4"></a>
## `lmx_sobol_i8_bit_lo0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `longlong` | Integer whose highest set bit or lowest clear bit is located. † |

**LMX result type:** `int`.

```c
int lmx_sobol_i8_bit_lo0 ( long long int n )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_i8_bit_lo0`](../random.lm2#L3344):**

```lm2
random\sobol\lmx_sobol_i8_bit_lo0(input_n)
```

**C implementation:** [sobol_c99.c:14060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-14060)

Source: [lmx_sobol.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-15) · [LMX adapter: random.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3334)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_5d89d35b53330372"></a>
## `lmx_sobol_i8_max`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `longlong` | One of the two integers compared to select the maximum or minimum. † |
| `i2` | `longlong` | One of the two integers compared to select the maximum or minimum. † |

**LMX result type:** `longlong`.

```c
long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Call shape [`lmx_sobol_i8_max`](../random.lm2#L3324):**

```lm2
random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
```

**C implementation:** [sobol_c99.c:27858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27858)

Source: [lmx_sobol.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-16) · [LMX adapter: random.lm2:3318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3318)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_c7432dabe4d0b62b"></a>
## `lmx_sobol_i8_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i1` | `longlong` | One of the two integers compared to select the maximum or minimum. † |
| `i2` | `longlong` | One of the two integers compared to select the maximum or minimum. † |

**LMX result type:** `longlong`.

```c
long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )
```

**Native result:** `long long int`.

**Call shape [`lmx_sobol_i8_min`](../random.lm2#L3330):**

```lm2
random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
```

**C implementation:** [sobol_c99.c:27897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27897)

Source: [lmx_sobol.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-17) · [LMX adapter: random.lm2:3318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3318)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ecc1af41f18c7ad4"></a>
## `lmx_sobol_i8_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | Dimension of each point in the Sobol low-discrepancy sequence. † |
| `seed` | `@longlong` | Sequence index of the requested Sobol point, updated for the next call; this is not a random-generator seed. † |
| `quasi` | `@[]double` | Output coordinates of the Sobol point, with dim_num components. † |

```c
void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sobol_i8_sobol`](../random.lm2#L3399):**

```lm2
random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
```

**C implementation:** [sobol_c99.c:28530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28530)

Source: [lmx_sobol.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-18) · [LMX adapter: random.lm2:3390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3390)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_a3d3f56dd0689856"></a>
## `lmx_sobol_i8_sobol_generate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `int` | Number of coordinates per generated Sobol point. † |
| `n` | `int` | Number of Sobol points to generate. † |
| `skip` | `int` | Number of initial Sobol points to skip before generating the batch. † |

**LMX result type:** `@double`.

```c
double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )
```

**Native result:** `double *`.

**Call shape [`lmx_sobol_i8_sobol_generate`](../random.lm2#L3287):**

```lm2
random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
```

**C implementation:** [sobol_c99.c:28546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28546)

Source: [lmx_sobol.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-19) · [LMX adapter: random.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3280)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_1fb22e8da2737599"></a>
## `lmx_sobol_i8_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `longlong` | One endpoint of the inclusive interval for the generated pseudorandom integer; the implementation accepts either endpoint order. † |
| `c` | `longlong` | One endpoint of the inclusive interval for the generated pseudorandom integer; the implementation accepts either endpoint order. † |
| `seed` | `@int` | [in,out] the "seed" value, which should NOT be 0. On output, SEED has been updated. |

**LMX result type:** `longlong`.

```c
long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )
```

**Native result:** `long long int`.

**Call shape [`lmx_sobol_i8_uniform`](../random.lm2#L3414):**

```lm2
random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
```

**C implementation:** [sobol_c99.c:27936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27936)

Source: [lmx_sobol.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-20) · [LMX adapter: random.lm2:3404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3404) · [sobol_c99.c:27989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27989)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_ee6516435c4caafb"></a>
## `lmx_sobol_r4_nint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `float` | [in] the value. |

**LMX result type:** `int`.

```c
int lmx_sobol_r4_nint ( float x )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_r4_nint`](../random.lm2#L3266):**

```lm2
random\sobol\lmx_sobol_r4_nint(input_x)
```

**C implementation:** [sobol_c99.c:28034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28034)

Source: [lmx_sobol.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-22) · [LMX adapter: random.lm2:3261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3261) · [sobol_c99.c:28069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28069)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_7b372a982e3c3a3b"></a>
## `lmx_sobol_r4_uniform_01`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `@int` | [in,out] the "seed" value. Normally, this value should not be 0. On output, SEED has been updated. |

**LMX result type:** `float`.

```c
float lmx_sobol_r4_uniform_01 ( int * seed )
```

**Native result:** `float`.

**Call shape [`lmx_sobol_r4_uniform_01`](../random.lm2#L3435):**

```lm2
random\sobol\lmx_sobol_r4_uniform_01(input_seed)
```

**C implementation:** [sobol_c99.c:28089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28089)

Source: [lmx_sobol.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-23) · [LMX adapter: random.lm2:3429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3429) · [sobol_c99.c:28154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28154)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_9703ea58babe1d68"></a>
## `lmx_sobol_r8_nint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `double` | [in] the value. |

**LMX result type:** `int`.

```c
int lmx_sobol_r8_nint ( double x )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_r8_nint`](../random.lm2#L3256):**

```lm2
random\sobol\lmx_sobol_r8_nint(input_x)
```

**C implementation:** [sobol_c99.c:28190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28190)

Source: [lmx_sobol.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-25) · [LMX adapter: random.lm2:3251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3251) · [sobol_c99.c:28225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28225)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_0de5ce3d6c26ad63"></a>
## `lmx_sobol_r8_uniform_01`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `@int` | [in,out] the "seed" value. Normally, this value should not be 0. On output, SEED has been updated. |

**LMX result type:** `double`.

```c
double lmx_sobol_r8_uniform_01 ( int * seed )
```

**Native result:** `double`.

**Call shape [`lmx_sobol_r8_uniform_01`](../random.lm2#L3425):**

```lm2
random\sobol\lmx_sobol_r8_uniform_01(input_seed)
```

**C implementation:** [sobol_c99.c:28245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28245)

Source: [lmx_sobol.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-26) · [LMX adapter: random.lm2:3419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3419) · [sobol_c99.c:28310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28310)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_31fbb99a05d7ccf8"></a>
## `lmx_sobol_r8mat_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output_filename` | `const: @char` | [in] the output filename. |
| `m` | `int` | [in] the spatial dimension. |
| `n` | `int` | [in] the number of points. |
| `table` | `@[]double` | [in] the table data. |

```c
void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )
```

**Native result:** `void`.

**Call shape [`lmx_sobol_r8mat_write`](../random.lm2#L3358):**

```lm2
random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
```

**C implementation:** [sobol_c99.c:28346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28346)

Source: [lmx_sobol.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-28) · [LMX adapter: random.lm2:3349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3349) · [sobol_c99.c:28374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28374) · [sobol_c99.c:28376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28376) · [sobol_c99.c:28372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28372) · [sobol_c99.c:28378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28378)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)


<a id="method-capi_336debb95638c716"></a>
## `lmx_sobol_tau_sobol`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dim_num` | `int` | [in] the spatial dimension. Only values of 1 through 13 will result in useful responses. |

**LMX result type:** `int`.

```c
int lmx_sobol_tau_sobol ( int dim_num )
```

**Native result:** `int`.

**Call shape [`lmx_sobol_tau_sobol`](../random.lm2#L3276):**

```lm2
random\sobol\lmx_sobol_tau_sobol(input_dim_num)
```

**C implementation:** [sobol_c99.c:28398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28398)

Source: [lmx_sobol.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-30) · [LMX adapter: random.lm2:3271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3271) · [sobol_c99.c:28468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28468)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)
