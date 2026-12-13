# numeric_extra:pcg-c — method reference

Pinned source version: `snapshot 83252d9c23df`. License: Apache-2.0 OR MIT.

<a id="example"></a>
## LMX example · `pcg_output_rxs_m_xs_32_32`

Map 32-bit PCG state 42 to an output word.

```lm2
OutputWord:
    return: uint32_t
    run:
        uint32_t: state := 42
        return: random\pcg_c\pcg_output_rxs_m_xs_32_32(state)
```

This yields 2522215345. Advancing the state to generate the next word is a separate operation.

[`pcg_output_rxs_m_xs_32_32`](#method-capi_29228789d5154372)

## Practical examples

- [A reproducible random sequence](#scenario-pcg-repeatable-sequence)
- [A die without modulo bias](#scenario-pcg-six-sided-die)

## Function examples

[`pcg32_advance`](#worked-capi_a81c2d614052124c) · [`pcg32_boundedrand`](#worked-capi_e504df620dea81e7) · [`pcg32_random`](#worked-capi_6cacf3f78955b313) · [`pcg_mcg_16_rxs_m_8_boundedrand_r`](#worked-capi_384b5e895951fe18)

[`pcg_mcg_16_rxs_m_8_random_r`](#worked-capi_4a0d30f716c037cc) · [`pcg_mcg_8_step_r`](#worked-capi_f45dd730f271d06a) · [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](#worked-capi_97bfb1fd1d0e92c1) · [`pcg_oneseq_16_rxs_m_8_random_r`](#worked-capi_501cd816b56f49a3)

[`pcg_oneseq_8_step_r`](#worked-capi_6f62801bec8a7cc0) · [`pcg_output_rxs_m_16_8`](#worked-capi_91cf6ca547688e22) · [`pcg_setseq_16_rxs_m_8_boundedrand_r`](#worked-capi_0f74905c382ddc8b) · [`pcg_setseq_16_rxs_m_8_random_r`](#worked-capi_db8d67e833c630e5)

[`pcg_setseq_8_step_r`](#worked-capi_ef957a575cb0001c) · [`pcg_unique_16_rxs_m_8_boundedrand_r`](#worked-capi_1e5d955c16e22d2a) · [`pcg_unique_16_rxs_m_8_random_r`](#worked-capi_0fb0e028e13e6874) · [`pcg_unique_8_step_r`](#worked-capi_582a1125e29160ce)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a81c2d614052124c"></a>
## `pcg32_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
extern void pcg32_advance ( uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg32_advance`](../random.lm2#L2684):**

```lm2
random\pcg_c\pcg32_advance(input_delta)
```

<a id="worked-capi_a81c2d614052124c"></a>
**LMX example · `pcg32_advance`**

Count calls to `pcg32_advance` while processing the next item.

```lm2
if: hasItem
    random\pcg_c\pcg32_advance(delta)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**C implementation:** [pcg-global-32.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-50)

Source: [pcg_variants.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2497) · [LMX adapter: random.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2680)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2497 (pcg-c: pcg32_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2497) · [LMX adapter: random.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2680)


<a id="method-capi_e504df620dea81e7"></a>
## `pcg32_boundedrand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcg32_boundedrand ( uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg32_boundedrand`](../random.lm2#L2625):**

```lm2
random\pcg_c\pcg32_boundedrand(input_bound)
```

<a id="worked-capi_e504df620dea81e7"></a>
**LMX example · `pcg32_boundedrand`**

Roll a six-sided die.

```lm2
uint32_t: sides := 6, face := random\pcg_c\pcg32_boundedrand(sides) + 1
```

The call yields 0 through 5. Adding one produces 1 through 6.

**C implementation:** [pcg-global-32.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-40)

Source: [pcg_variants.h:2495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2495) · [LMX adapter: random.lm2:2620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2620)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2495 (pcg-c: pcg32_boundedrand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2495) · [LMX adapter: random.lm2:2620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2620)


<a id="method-capi_6cacf3f78955b313"></a>
## `pcg32_random`

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcg32_random ( void )
```

**Native result:** `uint32_t`.

**Call shape [`pcg32_random`](../random.lm2#L1761):**

```lm2
random\pcg_c\pcg32_random()
```

<a id="worked-capi_6cacf3f78955b313"></a>
**LMX example · `pcg32_random`**

Compare the result of `pcg32_random` with a reference value `expected` of the same type.

```lm2
uint32_t: observed := random\pcg_c\pcg32_random()
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [pcg-global-32.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-35)

Source: [pcg_variants.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2494) · [LMX adapter: random.lm2:1756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1756)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2494 (pcg-c: pcg32_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2494) · [LMX adapter: random.lm2:1756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1756)


<a id="method-capi_5971cc980d84298c"></a>
## `pcg32_srandom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |
| `seq` | `uint64_t` | Sequence selector that chooses the PCG random stream independently of the initial state seed. † |

```c
extern void pcg32_srandom ( uint64_t seed , uint64_t seq )
```

**Native result:** `void`.

**Call shape [`pcg32_srandom`](../random.lm2#L2693):**

```lm2
random\pcg_c\pcg32_srandom(input_seed input_seq)
```

**C implementation:** [pcg-global-32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-45)

Source: [pcg_variants.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2496) · [LMX adapter: random.lm2:2688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2688)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2496 (pcg-c: pcg32_srandom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2496) · [LMX adapter: random.lm2:2688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2688)


<a id="method-capi_74bbb2706c65b166"></a>
## `pcg64_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
extern void pcg64_advance ( pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg64_advance`](../random.lm2#L1790):**

```lm2
random\pcg_c\pcg64_advance(input_delta)
```

Source: [pcg_variants.h:2503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2503) · [LMX adapter: random.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1786)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2503 (pcg-c: pcg64_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2503) · [LMX adapter: random.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1786)


<a id="method-capi_ee018d3b2a88ffb2"></a>
## `pcg64_boundedrand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t pcg64_boundedrand ( uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg64_boundedrand`](../random.lm2#L2676):**

```lm2
random\pcg_c\pcg64_boundedrand(input_bound)
```

Source: [pcg_variants.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2501) · [LMX adapter: random.lm2:2671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2671)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2501 (pcg-c: pcg64_boundedrand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2501) · [LMX adapter: random.lm2:2671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2671)


<a id="method-capi_8a8c907238750d0e"></a>
## `pcg64_random`

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
extern uint64_t pcg64_random ( void )
```

**Native result:** `uint64_t`.

**Call shape [`pcg64_random`](../random.lm2#L1769):**

```lm2
random\pcg_c\pcg64_random()
```

Source: [pcg_variants.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2500) · [LMX adapter: random.lm2:1764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1764)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2500 (pcg-c: pcg64_random)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2500) · [LMX adapter: random.lm2:1764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1764)


<a id="method-capi_f92079e77ad6691a"></a>
## `pcg64_srandom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `pcg128_t` | Seed used to initialize the pseudorandom-number state. † |
| `seq` | `pcg128_t` | Sequence selector that chooses the PCG random stream independently of the initial state seed. † |

```c
extern void pcg64_srandom ( pcg128_t seed , pcg128_t seq )
```

**Native result:** `void`.

**Call shape [`pcg64_srandom`](../random.lm2#L1799):**

```lm2
random\pcg_c\pcg64_srandom(input_seed input_seq)
```

Source: [pcg_variants.h:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2502) · [LMX adapter: random.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1794)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2502 (pcg-c: pcg64_srandom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2502) · [LMX adapter: random.lm2:1794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1794)


<a id="method-capi_6ccb3ebc25abf562"></a>
## `pcg_advance_lcg_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `pcg128_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `pcg128_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `pcg128_t`.

```c
extern pcg128_t pcg_advance_lcg_128 ( pcg128_t state , pcg128_t delta , pcg128_t cur_mult , pcg128_t cur_plus )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_advance_lcg_128`](../random.lm2#L1825):**

```lm2
random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
```

Source: [pcg_variants.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-400) · [LMX adapter: random.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1817)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:400 (pcg-c: pcg_advance_lcg_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-400) · [LMX adapter: random.lm2:1817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1817)


<a id="method-capi_952fea5211ca5731"></a>
## `pcg_advance_lcg_16`

Multi-step advance functions (jump-ahead, jump-back)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint16_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint16_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint16_t`.

```c
extern uint16_t pcg_advance_lcg_16 ( uint16_t state , uint16_t delta , uint16_t cur_mult , uint16_t cur_plus )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_advance_lcg_16`](../random.lm2#L2593):**

```lm2
random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Details from the library documentation</summary>

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

</details>

**C implementation:** [pcg-advance-16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=en#line-44)

Source: [pcg-advance-16.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=en#line-33) · [pcg_variants.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-392) · [LMX adapter: random.lm2:2584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2584)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:392 (pcg-c: pcg_advance_lcg_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-392) · [LMX adapter: random.lm2:2584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2584)


<a id="method-capi_e000c6683127fa83"></a>
## `pcg_advance_lcg_32`

Multi-step advance functions (jump-ahead, jump-back)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint32_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint32_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcg_advance_lcg_32 ( uint32_t state , uint32_t delta , uint32_t cur_mult , uint32_t cur_plus )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_advance_lcg_32`](../random.lm2#L2647):**

```lm2
random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Details from the library documentation</summary>

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

</details>

**C implementation:** [pcg-advance-32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=en#line-44)

Source: [pcg-advance-32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=en#line-33) · [pcg_variants.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-394) · [LMX adapter: random.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2638)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:394 (pcg-c: pcg_advance_lcg_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-394) · [LMX adapter: random.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2638)


<a id="method-capi_ca9649cb98eec0d8"></a>
## `pcg_advance_lcg_64`

Multi-step advance functions (jump-ahead, jump-back)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint64_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint64_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t pcg_advance_lcg_64 ( uint64_t state , uint64_t delta , uint64_t cur_mult , uint64_t cur_plus )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_advance_lcg_64`](../random.lm2#L2721):**

```lm2
random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Details from the library documentation</summary>

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

</details>

**C implementation:** [pcg-advance-64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=en#line-44)

Source: [pcg-advance-64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=en#line-33) · [pcg_variants.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-396) · [LMX adapter: random.lm2:2712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2712)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:396 (pcg-c: pcg_advance_lcg_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-396) · [LMX adapter: random.lm2:2712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2712)


<a id="method-capi_99c5fdabb60cd9ad"></a>
## `pcg_advance_lcg_8`

Multi-step advance functions (jump-ahead, jump-back)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint8_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint8_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint8_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint8_t`.

```c
extern uint8_t pcg_advance_lcg_8 ( uint8_t state , uint8_t delta , uint8_t cur_mult , uint8_t cur_plus )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_advance_lcg_8`](../random.lm2#L2770):**

```lm2
random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
```

<details>
<summary>Details from the library documentation</summary>

Multi-step advance functions (jump-ahead, jump-back)

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

</details>

**C implementation:** [pcg-advance-8.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=en#line-44)

Source: [pcg-advance-8.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=en#line-33) · [pcg_variants.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-388) · [LMX adapter: random.lm2:2761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2761) · [pcg_variants.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-390) · [LMX adapter: random.lm2:2761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2761)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:390 (pcg-c: pcg_advance_lcg_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-390) · [LMX adapter: random.lm2:2761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2761)


<a id="method-capi_315539de2b3d6c0e"></a>
## `pcg_mcg_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_128_advance_r`](../random.lm2#L847):**

```lm2
random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

Source: [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:625 (pcg-c: pcg_mcg_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)


<a id="method-capi_4e620ae50ec0a2a3"></a>
## `pcg_mcg_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../random.lm2#L893):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2069 (pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_77d9402eeed530c2"></a>
## `pcg_mcg_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_rxs_m_64_random_r`](../random.lm2#L1883):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2061 (pcg-c: pcg_mcg_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_485f42077a7dbeab"></a>
## `pcg_mcg_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_128_srandom_r`](../random.lm2#L869):**

```lm2
random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

Source: [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:812 (pcg-c: pcg_mcg_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)


<a id="method-capi_2ea24c83e6ecc7c5"></a>
## `pcg_mcg_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_128_step_r`](../random.lm2#L1946):**

```lm2
random\pcg_c\pcg_mcg_128_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

Source: [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:618 (pcg-c: pcg_mcg_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)


<a id="method-capi_e011c8c5d78fca7c"></a>
## `pcg_mcg_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../random.lm2#L899):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1480 (pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_0aa19787a855ab51"></a>
## `pcg_mcg_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rr_64_random_r`](../random.lm2#L1888):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1472 (pcg-c: pcg_mcg_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_481a05759909255e"></a>
## `pcg_mcg_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../random.lm2#L905):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1169 (pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_2d7001d0e0bceea0"></a>
## `pcg_mcg_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rs_64_random_r`](../random.lm2#L1893):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1161 (pcg-c: pcg_mcg_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_a09850d8391e1f73"></a>
## `pcg_mcg_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../random.lm2#L911):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2233 (pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_0898f8b101e7f21f"></a>
## `pcg_mcg_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsl_rr_64_random_r`](../random.lm2#L1898):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2225 (pcg-c: pcg_mcg_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_8b99675462eb5062"></a>
## `pcg_mcg_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_16_advance_r`](../random.lm2#L987):**

```lm2
random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

Source: [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:473 (pcg-c: pcg_mcg_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)


<a id="method-capi_384b5e895951fe18"></a>
## `pcg_mcg_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../random.lm2#L1033):**

```lm2
random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

<a id="worked-capi_384b5e895951fe18"></a>
**LMX example · `pcg_mcg_16_rxs_m_8_boundedrand_r`**

Compare the result of `pcg_mcg_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(rng bound)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2013 (pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_4a0d30f716c037cc"></a>
## `pcg_mcg_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_rxs_m_8_random_r`](../random.lm2#L1980):**

```lm2
random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
```

<a id="worked-capi_4a0d30f716c037cc"></a>
**LMX example · `pcg_mcg_16_rxs_m_8_random_r`**

Compare the result of `pcg_mcg_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(rng)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2006 (pcg-c: pcg_mcg_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_fb07d877f4d21bae"></a>
## `pcg_mcg_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_16_srandom_r`](../random.lm2#L1009):**

```lm2
random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

Source: [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:710 (pcg-c: pcg_mcg_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)


<a id="method-capi_cf7c92c6cc9c9138"></a>
## `pcg_mcg_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_16_step_r`](../random.lm2#L2031):**

```lm2
random\pcg_c\pcg_mcg_16_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

Source: [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:468 (pcg-c: pcg_mcg_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)


<a id="method-capi_58a5d7e9a6f8b73b"></a>
## `pcg_mcg_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1039):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1424 (pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_abea6e4544cb03d8"></a>
## `pcg_mcg_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rr_8_random_r`](../random.lm2#L1985):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1417 (pcg-c: pcg_mcg_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_1253f0c848c86fef"></a>
## `pcg_mcg_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1045):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1113 (pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_533d0776b7e6f1a2"></a>
## `pcg_mcg_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rs_8_random_r`](../random.lm2#L1990):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1106 (pcg-c: pcg_mcg_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_4ba60886e68d39f8"></a>
## `pcg_mcg_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_32_advance_r`](../random.lm2#L1169):**

```lm2
random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

Source: [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:521 (pcg-c: pcg_mcg_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)


<a id="method-capi_c2232d81c13ec2d6"></a>
## `pcg_mcg_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../random.lm2#L1093):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2031 (pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_0ca0c5a6a34aeb81"></a>
## `pcg_mcg_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_rxs_m_16_random_r`](../random.lm2#L2051):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2024 (pcg-c: pcg_mcg_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_ddf27cf90bccb526"></a>
## `pcg_mcg_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_32_srandom_r`](../random.lm2#L1191):**

```lm2
random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

Source: [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:743 (pcg-c: pcg_mcg_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)


<a id="method-capi_d590edc412813fd1"></a>
## `pcg_mcg_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_32_step_r`](../random.lm2#L2113):**

```lm2
random\pcg_c\pcg_mcg_32_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

Source: [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:516 (pcg-c: pcg_mcg_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)


<a id="method-capi_f2a5d2e6d270736a"></a>
## `pcg_mcg_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1099):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1442 (pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_277c72e356ecdca0"></a>
## `pcg_mcg_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rr_16_random_r`](../random.lm2#L2056):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1435 (pcg-c: pcg_mcg_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_87bc803d70e66f80"></a>
## `pcg_mcg_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1105):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1131 (pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_8e0a5d2e735bb2ae"></a>
## `pcg_mcg_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rs_16_random_r`](../random.lm2#L2061):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1124 (pcg-c: pcg_mcg_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_20d8d9d15e88695b"></a>
## `pcg_mcg_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_64_advance_r`](../random.lm2#L1321):**

```lm2
random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

Source: [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:569 (pcg-c: pcg_mcg_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)


<a id="method-capi_bb976145bbab438d"></a>
## `pcg_mcg_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../random.lm2#L1215):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2049 (pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_4eabf1e7d5578f80"></a>
## `pcg_mcg_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_rxs_m_32_random_r`](../random.lm2#L2133):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2042 (pcg-c: pcg_mcg_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_a5e7d24f6efa6373"></a>
## `pcg_mcg_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_64_srandom_r`](../random.lm2#L1343):**

```lm2
random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

Source: [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:776 (pcg-c: pcg_mcg_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)


<a id="method-capi_af098140c81eb9d2"></a>
## `pcg_mcg_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_64_step_r`](../random.lm2#L2222):**

```lm2
random\pcg_c\pcg_mcg_64_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

Source: [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:564 (pcg-c: pcg_mcg_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)


<a id="method-capi_71d47cccf9a07b6f"></a>
## `pcg_mcg_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1221):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1460 (pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_0af115dece32ab23"></a>
## `pcg_mcg_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rr_32_random_r`](../random.lm2#L2138):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1453 (pcg-c: pcg_mcg_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_f11aa83b64a612f3"></a>
## `pcg_mcg_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1227):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1149 (pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_c16a08d7e41b3471"></a>
## `pcg_mcg_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rs_32_random_r`](../random.lm2#L2143):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1142 (pcg-c: pcg_mcg_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_eff099859e59ff83"></a>
## `pcg_mcg_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1233):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2213 (pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_2848bb94cae716e0"></a>
## `pcg_mcg_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsl_rr_32_random_r`](../random.lm2#L2148):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2206 (pcg-c: pcg_mcg_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_deffe3a4bada7f8c"></a>
## `pcg_mcg_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_8_advance_r`](../random.lm2#L1377):**

```lm2
random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

Source: [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:426 (pcg-c: pcg_mcg_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)


<a id="method-capi_a56651c32f65409a"></a>
## `pcg_mcg_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_8_srandom_r`](../random.lm2#L1399):**

```lm2
random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

Source: [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:678 (pcg-c: pcg_mcg_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)


<a id="method-capi_f45dd730f271d06a"></a>
## `pcg_mcg_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_8_step_r`](../random.lm2#L2252):**

```lm2
random\pcg_c\pcg_mcg_8_step_r(input_rng)
```

<a id="worked-capi_f45dd730f271d06a"></a>
**LMX example · `pcg_mcg_8_step_r`**

Count calls to `pcg_mcg_8_step_r` while processing the next item.

```lm2
if: hasItem
    random\pcg_c\pcg_mcg_8_step_r(rng)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

Source: [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:421 (pcg-c: pcg_mcg_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)


<a id="method-capi_d897b771ec04af1f"></a>
## `pcg_oneseq_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_128_advance_r`](../random.lm2#L853):**

```lm2
random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

Source: [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:609 (pcg-c: pcg_oneseq_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)


<a id="method-capi_4b06a58d11c610b5"></a>
## `pcg_oneseq_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L917):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1839 (pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_f2900f5154f6f48d"></a>
## `pcg_oneseq_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_rxs_m_64_random_r`](../random.lm2#L1903):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1831 (pcg-c: pcg_oneseq_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_d1e139d4cafa5abb"></a>
## `pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L819):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

Source: [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1581 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)


<a id="method-capi_9e567e940e19edf3"></a>
## `pcg_oneseq_128_rxs_m_xs_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../random.lm2#L1859):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

Source: [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1572 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)


<a id="method-capi_ee8ebedc76a2be7b"></a>
## `pcg_oneseq_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_128_srandom_r`](../random.lm2#L875):**

```lm2
random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

Source: [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:801 (pcg-c: pcg_oneseq_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)


<a id="method-capi_271d42e3b592bafb"></a>
## `pcg_oneseq_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_128_step_r`](../random.lm2#L1951):**

```lm2
random\pcg_c\pcg_oneseq_128_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

Source: [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:601 (pcg-c: pcg_oneseq_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)


<a id="method-capi_41828eb97a01a35d"></a>
## `pcg_oneseq_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L923):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1247 (pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_b6bec9dc7cf062b1"></a>
## `pcg_oneseq_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rr_64_random_r`](../random.lm2#L1908):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1238 (pcg-c: pcg_oneseq_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_9e4a0170375de54b"></a>
## `pcg_oneseq_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L929):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:936 (pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_2fb1a8894ec065ae"></a>
## `pcg_oneseq_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rs_64_random_r`](../random.lm2#L1913):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:927 (pcg-c: pcg_oneseq_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_39f119b0afdb77f5"></a>
## `pcg_oneseq_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L935):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2111 (pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_fde3e0f255b24e15"></a>
## `pcg_oneseq_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_64_random_r`](../random.lm2#L1918):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2102 (pcg-c: pcg_oneseq_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_f3ca2055211e8cd1"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L825):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

Source: [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2276 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)


<a id="method-capi_de869eca00a8218c"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L1864):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

Source: [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2267 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)


<a id="method-capi_e53e067c7ea173f5"></a>
## `pcg_oneseq_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_16_advance_r`](../random.lm2#L993):**

```lm2
random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

Source: [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:462 (pcg-c: pcg_oneseq_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)


<a id="method-capi_97bfb1fd1d0e92c1"></a>
## `pcg_oneseq_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1051):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

<a id="worked-capi_97bfb1fd1d0e92c1"></a>
**LMX example · `pcg_oneseq_16_rxs_m_8_boundedrand_r`**

Compare the result of `pcg_oneseq_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(rng bound)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1783 (pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_501cd816b56f49a3"></a>
## `pcg_oneseq_16_rxs_m_8_random_r`

Generation functions for RXS M

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_rxs_m_8_random_r`](../random.lm2#L1996):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
```

<a id="worked-capi_501cd816b56f49a3"></a>
**LMX example · `pcg_oneseq_16_rxs_m_8_random_r`**

Compare the result of `pcg_oneseq_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(rng)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1774) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975) · [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1776 (pcg-c: pcg_oneseq_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_98df24e0a4a0672a"></a>
## `pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L971):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522) · [LMX adapter: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

Source: [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522) · [LMX adapter: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1522 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522) · [LMX adapter: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)


<a id="method-capi_69c1e0ffad3a33d4"></a>
## `pcg_oneseq_16_rxs_m_xs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../random.lm2#L1966):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514) · [LMX adapter: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

Source: [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514) · [LMX adapter: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1514 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514) · [LMX adapter: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)


<a id="method-capi_75e3764763cf19fa"></a>
## `pcg_oneseq_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_16_srandom_r`](../random.lm2#L1015):**

```lm2
random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

Source: [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:701 (pcg-c: pcg_oneseq_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)


<a id="method-capi_0560a6c6972facd6"></a>
## `pcg_oneseq_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_16_step_r`](../random.lm2#L2036):**

```lm2
random\pcg_c\pcg_oneseq_16_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

Source: [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:456 (pcg-c: pcg_oneseq_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)


<a id="method-capi_4edc5709be983b83"></a>
## `pcg_oneseq_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1057):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1190 (pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_2c3feb7e0607a66a"></a>
## `pcg_oneseq_16_xsh_rr_8_random_r`

Generation functions for XSH RR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rr_8_random_r`](../random.lm2#L2002):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1181) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975) · [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1183 (pcg-c: pcg_oneseq_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_34f7bac947f1ce0b"></a>
## `pcg_oneseq_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1063):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:879 (pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_fd3bdc617da22ae2"></a>
## `pcg_oneseq_16_xsh_rs_8_random_r`

Generation functions for XSH RS

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rs_8_random_r`](../random.lm2#L2008):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-870) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975) · [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:872 (pcg-c: pcg_oneseq_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_bb4ecf84019e8676"></a>
## `pcg_oneseq_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_32_advance_r`](../random.lm2#L1175):**

```lm2
random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

Source: [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:510 (pcg-c: pcg_oneseq_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)


<a id="method-capi_caf983b07d91275e"></a>
## `pcg_oneseq_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1111):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1801 (pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_bde30eabd2d27980"></a>
## `pcg_oneseq_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_rxs_m_16_random_r`](../random.lm2#L2066):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1794 (pcg-c: pcg_oneseq_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_06cb0d49ee1593be"></a>
## `pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1153):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541) · [LMX adapter: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

Source: [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541) · [LMX adapter: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1541 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541) · [LMX adapter: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)


<a id="method-capi_71be1db371407af7"></a>
## `pcg_oneseq_32_rxs_m_xs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2100):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533) · [LMX adapter: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

Source: [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533) · [LMX adapter: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1533 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533) · [LMX adapter: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)


<a id="method-capi_6399f7e6ea7875bd"></a>
## `pcg_oneseq_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_32_srandom_r`](../random.lm2#L1197):**

```lm2
random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

Source: [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:734 (pcg-c: pcg_oneseq_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)


<a id="method-capi_40441bda36c931a8"></a>
## `pcg_oneseq_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_32_step_r`](../random.lm2#L2118):**

```lm2
random\pcg_c\pcg_oneseq_32_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

Source: [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:504 (pcg-c: pcg_oneseq_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)


<a id="method-capi_1ddc73ea577e45cc"></a>
## `pcg_oneseq_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1117):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1208 (pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_ecbe551e0259cbd6"></a>
## `pcg_oneseq_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rr_16_random_r`](../random.lm2#L2071):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1201 (pcg-c: pcg_oneseq_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_3f367bcec7a5febd"></a>
## `pcg_oneseq_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1123):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:897 (pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_764b87aac1d83311"></a>
## `pcg_oneseq_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rs_16_random_r`](../random.lm2#L2076):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:890 (pcg-c: pcg_oneseq_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_96fbdbd062a37cb8"></a>
## `pcg_oneseq_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_64_advance_r`](../random.lm2#L1327):**

```lm2
random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

Source: [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:558 (pcg-c: pcg_oneseq_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)


<a id="method-capi_94c4431a0cbfb22a"></a>
## `pcg_oneseq_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1239):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1819 (pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_9847527ac1a0e84e"></a>
## `pcg_oneseq_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_rxs_m_32_random_r`](../random.lm2#L2153):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1812 (pcg-c: pcg_oneseq_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_976f47f7cd46e142"></a>
## `pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1293):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

Source: [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1560 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)


<a id="method-capi_ea996d9a1817be5d"></a>
## `pcg_oneseq_64_rxs_m_xs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2198):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

Source: [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1552 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)


<a id="method-capi_e769c4bdb43fd285"></a>
## `pcg_oneseq_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_64_srandom_r`](../random.lm2#L1349):**

```lm2
random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

Source: [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:767 (pcg-c: pcg_oneseq_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)


<a id="method-capi_9aab5cfec310b5c3"></a>
## `pcg_oneseq_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_64_step_r`](../random.lm2#L2227):**

```lm2
random\pcg_c\pcg_oneseq_64_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

Source: [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:552 (pcg-c: pcg_oneseq_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)


<a id="method-capi_a02c6db75b7a7d7d"></a>
## `pcg_oneseq_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1245):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1226 (pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_a77e639a6f13317a"></a>
## `pcg_oneseq_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rr_32_random_r`](../random.lm2#L2158):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1219 (pcg-c: pcg_oneseq_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_cdb85f61eb9afb9b"></a>
## `pcg_oneseq_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1251):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:915 (pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_0da45422c6fc092c"></a>
## `pcg_oneseq_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rs_32_random_r`](../random.lm2#L2163):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:908 (pcg-c: pcg_oneseq_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_8f02453f3820eabd"></a>
## `pcg_oneseq_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1257):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2090 (pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_0f87796dc209ed7c"></a>
## `pcg_oneseq_64_xsl_rr_32_random_r`

Generation functions for XSL RR (only defined for "large" types)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_32_random_r`](../random.lm2#L2169):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:2081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2081) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128) · [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2083 (pcg-c: pcg_oneseq_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_90e6cf3d9c7d4335"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1299):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

Source: [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2255 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)


<a id="method-capi_77a2737c374e2d80"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_random_r`

Generation functions for XSL RR RR (only defined for "large" types)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2204):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

Source: [pcg_variants.h:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2245) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193) · [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2247 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)


<a id="method-capi_12f80f2164a8f7ef"></a>
## `pcg_oneseq_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_8_advance_r`](../random.lm2#L1383):**

```lm2
random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

Source: [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:415 (pcg-c: pcg_oneseq_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)


<a id="method-capi_b9573cac2996157a"></a>
## `pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_8 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1367):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503) · [LMX adapter: random.lm2:1360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1360)

Source: [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503) · [LMX adapter: random.lm2:1360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1360)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1503 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503) · [LMX adapter: random.lm2:1360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1360)


<a id="method-capi_b2c1e9fde94e9d79"></a>
## `pcg_oneseq_8_rxs_m_xs_8_random_r`

Generation functions for RXS M XS (no MCG versions because they don't make sense when you want to use the entire state)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_random_r ( struct pcg_state_8 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2244):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496) · [LMX adapter: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237)

Source: [pcg_variants.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1492) · [LMX adapter: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237) · [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496) · [LMX adapter: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1496 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496) · [LMX adapter: random.lm2:2237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237)


<a id="method-capi_93920cefc66320a8"></a>
## `pcg_oneseq_8_srandom_r`

Functions to seed the RNG state, one version for each size and each style. Unlike the step functions, regular users can and should call these functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_8_srandom_r`](../random.lm2#L1407):**

```lm2
random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

Source: [pcg_variants.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-665) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393) · [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:670 (pcg-c: pcg_oneseq_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)


<a id="method-capi_6f62801bec8a7cc0"></a>
## `pcg_oneseq_8_step_r`

Functions to advance the underlying LCG, one version for each size and each style. These functions are considered semi-private. There is rarely a good reason to call them directly.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_8_step_r`](../random.lm2#L2259):**

```lm2
random\pcg_c\pcg_oneseq_8_step_r(input_rng)
```

<a id="worked-capi_6f62801bec8a7cc0"></a>
**LMX example · `pcg_oneseq_8_step_r`**

Count calls to `pcg_oneseq_8_step_r` while processing the next item.

```lm2
if: hasItem
    random\pcg_c\pcg_oneseq_8_step_r(rng)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

Source: [pcg_variants.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-404) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248) · [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:409 (pcg-c: pcg_oneseq_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)


<a id="method-capi_18c52caf12dae04a"></a>
## `pcg_output_rxs_m_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_rxs_m_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_rxs_m_128_64`](../random.lm2#L1834):**

```lm2
random\pcg_c\pcg_output_rxs_m_128_64(input_state)
```

**Implementation in header:** [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

Source: [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:225 (pcg-c: pcg_output_rxs_m_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)


<a id="method-capi_91cf6ca547688e22"></a>
## `pcg_output_rxs_m_16_8`

RXS M

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_rxs_m_16_8 ( uint16_t state )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_output_rxs_m_16_8`](../random.lm2#L2603):**

```lm2
random\pcg_c\pcg_output_rxs_m_16_8(input_state)
```

<a id="worked-capi_91cf6ca547688e22"></a>
**LMX example · `pcg_output_rxs_m_16_8`**

Compare the result of `pcg_output_rxs_m_16_8` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_output_rxs_m_16_8(state)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

Source: [pcg_variants.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-206) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597) · [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:208 (pcg-c: pcg_output_rxs_m_16_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)


<a id="method-capi_7100709028e7f878"></a>
## `pcg_output_rxs_m_32_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_rxs_m_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_rxs_m_32_16`](../random.lm2#L2656):**

```lm2
random\pcg_c\pcg_output_rxs_m_32_16(input_state)
```

**Implementation in header:** [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

Source: [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:213 (pcg-c: pcg_output_rxs_m_32_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)


<a id="method-capi_c37a96102b2e7d45"></a>
## `pcg_output_rxs_m_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_rxs_m_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_rxs_m_64_32`](../random.lm2#L2730):**

```lm2
random\pcg_c\pcg_output_rxs_m_64_32(input_state)
```

**Implementation in header:** [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

Source: [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:218 (pcg-c: pcg_output_rxs_m_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)


<a id="method-capi_76431fc0c0fa7b9e"></a>
## `pcg_output_rxs_m_xs_128_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_output_rxs_m_xs_128_128 ( pcg128_t state )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_output_rxs_m_xs_128_128`](../random.lm2#L1808):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
```

**Implementation in header:** [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196) · [LMX adapter: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

Source: [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196) · [LMX adapter: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:196 (pcg-c: pcg_output_rxs_m_xs_128_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196) · [LMX adapter: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)


<a id="method-capi_9ededd30c47967fe"></a>
## `pcg_output_rxs_m_xs_16_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_rxs_m_xs_16_16 ( uint16_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_rxs_m_xs_16_16`](../random.lm2#L2580):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
```

**Implementation in header:** [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176) · [LMX adapter: random.lm2:2575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2575)

Source: [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176) · [LMX adapter: random.lm2:2575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2575)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:176 (pcg-c: pcg_output_rxs_m_xs_16_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176) · [LMX adapter: random.lm2:2575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2575)


<a id="method-capi_29228789d5154372"></a>
## `pcg_output_rxs_m_xs_32_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_rxs_m_xs_32_32 ( uint32_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_rxs_m_xs_32_32`](../random.lm2#L2634):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
```

**Implementation in header:** [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182) · [LMX adapter: random.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2629)

Source: [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182) · [LMX adapter: random.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2629)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:182 (pcg-c: pcg_output_rxs_m_xs_32_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182) · [LMX adapter: random.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2629)


<a id="method-capi_f3bd9cf6d602ee7f"></a>
## `pcg_output_rxs_m_xs_64_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_rxs_m_xs_64_64 ( uint64_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_rxs_m_xs_64_64`](../random.lm2#L2702):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
```

**Implementation in header:** [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

Source: [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:188 (pcg-c: pcg_output_rxs_m_xs_64_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)


<a id="method-capi_cbf4b3b1f4a1a21c"></a>
## `pcg_output_rxs_m_xs_8_8`

RXS M XS

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint8_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_rxs_m_xs_8_8 ( uint8_t state )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_output_rxs_m_xs_8_8`](../random.lm2#L2757):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
```

**Implementation in header:** [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170) · [LMX adapter: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751)

Source: [pcg_variants.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-168) · [LMX adapter: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751) · [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170) · [LMX adapter: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:170 (pcg-c: pcg_output_rxs_m_xs_8_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170) · [LMX adapter: random.lm2:2751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751)


<a id="method-capi_626247e930ffe1e3"></a>
## `pcg_output_xsh_rr_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsh_rr_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsh_rr_128_64`](../random.lm2#L1839):**

```lm2
random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
```

**Implementation in header:** [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

Source: [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:162 (pcg-c: pcg_output_xsh_rr_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)


<a id="method-capi_8b03f2d50c489aff"></a>
## `pcg_output_xsh_rr_16_8`

XSH RR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_xsh_rr_16_8 ( uint16_t state )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_output_xsh_rr_16_8`](../random.lm2#L2609):**

```lm2
random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
```

**Implementation in header:** [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

Source: [pcg_variants.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-144) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597) · [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:146 (pcg-c: pcg_output_xsh_rr_16_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)


<a id="method-capi_3db0da1708211245"></a>
## `pcg_output_xsh_rr_32_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_xsh_rr_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_xsh_rr_32_16`](../random.lm2#L2661):**

```lm2
random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
```

**Implementation in header:** [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

Source: [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:151 (pcg-c: pcg_output_xsh_rr_32_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)


<a id="method-capi_08b3bd63c21be8b8"></a>
## `pcg_output_xsh_rr_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_xsh_rr_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_xsh_rr_64_32`](../random.lm2#L2735):**

```lm2
random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
```

**Implementation in header:** [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

Source: [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:156 (pcg-c: pcg_output_xsh_rr_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)


<a id="method-capi_939e7300341cad1b"></a>
## `pcg_output_xsh_rs_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsh_rs_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsh_rs_128_64`](../random.lm2#L1844):**

```lm2
random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
```

**Implementation in header:** [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

Source: [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:138 (pcg-c: pcg_output_xsh_rs_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)


<a id="method-capi_da6e315c62fef63b"></a>
## `pcg_output_xsh_rs_16_8`

XSH RS

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_xsh_rs_16_8 ( uint16_t state )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_output_xsh_rs_16_8`](../random.lm2#L2615):**

```lm2
random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
```

**Implementation in header:** [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

Source: [pcg_variants.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-119) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597) · [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:121 (pcg-c: pcg_output_xsh_rs_16_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121) · [LMX adapter: random.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)


<a id="method-capi_defddfcd18dc2c4f"></a>
## `pcg_output_xsh_rs_32_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_xsh_rs_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_xsh_rs_32_16`](../random.lm2#L2666):**

```lm2
random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
```

**Implementation in header:** [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

Source: [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:126 (pcg-c: pcg_output_xsh_rs_32_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126) · [LMX adapter: random.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)


<a id="method-capi_db76e632941d62d6"></a>
## `pcg_output_xsh_rs_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_xsh_rs_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_xsh_rs_64_32`](../random.lm2#L2740):**

```lm2
random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
```

**Implementation in header:** [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

Source: [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:131 (pcg-c: pcg_output_xsh_rs_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)


<a id="method-capi_e2eb4f9fe839ea5a"></a>
## `pcg_output_xsl_rr_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsl_rr_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsl_rr_128_64`](../random.lm2#L1849):**

```lm2
random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
```

**Implementation in header:** [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

Source: [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:243 (pcg-c: pcg_output_xsl_rr_128_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243) · [LMX adapter: random.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)


<a id="method-capi_465cc051c3a7faf9"></a>
## `pcg_output_xsl_rr_64_32`

XSL RR (only defined for >= 64 bits)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_xsl_rr_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_xsl_rr_64_32`](../random.lm2#L2746):**

```lm2
random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
```

**Implementation in header:** [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

Source: [pcg_variants.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-234) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725) · [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:236 (pcg-c: pcg_output_xsl_rr_64_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236) · [LMX adapter: random.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)


<a id="method-capi_df650bdff5ac8312"></a>
## `pcg_output_xsl_rr_rr_128_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_output_xsl_rr_rr_128_128 ( pcg128_t state )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_output_xsl_rr_rr_128_128`](../random.lm2#L1813):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
```

**Implementation in header:** [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264) · [LMX adapter: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

Source: [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264) · [LMX adapter: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:264 (pcg-c: pcg_output_xsl_rr_rr_128_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264) · [LMX adapter: random.lm2:1803](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)


<a id="method-capi_26d668aa85cf7482"></a>
## `pcg_output_xsl_rr_rr_64_64`

XSL RR RR (only defined for >= 64 bits)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsl_rr_rr_64_64 ( uint64_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsl_rr_rr_64_64`](../random.lm2#L2708):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
```

**Implementation in header:** [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

Source: [pcg_variants.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-250) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697) · [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:252 (pcg-c: pcg_output_xsl_rr_rr_64_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252) · [LMX adapter: random.lm2:2697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)


<a id="method-capi_9c57dc7331564dea"></a>
## `pcg_rotr_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `pcg128_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_rotr_128 ( pcg128_t value , unsigned int rot )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_rotr_128`](../random.lm2#L807):**

```lm2
random\pcg_c\pcg_rotr_128(input_value input_rot)
```

**Implementation in header:** [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109) · [LMX adapter: random.lm2:800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-800)

Source: [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109) · [LMX adapter: random.lm2:800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-800)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:109 (pcg-c: pcg_rotr_128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109) · [LMX adapter: random.lm2:800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-800)


<a id="method-capi_62d6371796764174"></a>
## `pcg_rotr_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint16_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_rotr_16 ( uint16_t value , unsigned int rot )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_rotr_16`](../random.lm2#L1715):**

```lm2
random\pcg_c\pcg_rotr_16(input_value input_rot)
```

**Implementation in header:** [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76) · [LMX adapter: random.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1708)

Source: [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76) · [LMX adapter: random.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1708)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:76 (pcg-c: pcg_rotr_16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76) · [LMX adapter: random.lm2:1708](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1708)


<a id="method-capi_4f29a9cd2f2ca546"></a>
## `pcg_rotr_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint32_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_rotr_32 ( uint32_t value , unsigned int rot )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_rotr_32`](../random.lm2#L1727):**

```lm2
random\pcg_c\pcg_rotr_32(input_value input_rot)
```

**Implementation in header:** [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86) · [LMX adapter: random.lm2:1720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1720)

Source: [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86) · [LMX adapter: random.lm2:1720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1720)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:86 (pcg-c: pcg_rotr_32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86) · [LMX adapter: random.lm2:1720](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1720)


<a id="method-capi_7249e14e362ba561"></a>
## `pcg_rotr_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_rotr_64 ( uint64_t value , unsigned int rot )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_rotr_64`](../random.lm2#L1739):**

```lm2
random\pcg_c\pcg_rotr_64(input_value input_rot)
```

**Implementation in header:** [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96) · [LMX adapter: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1732)

Source: [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96) · [LMX adapter: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1732)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:96 (pcg-c: pcg_rotr_64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96) · [LMX adapter: random.lm2:1732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1732)


<a id="method-capi_4f1b77aa4f1093d9"></a>
## `pcg_rotr_8`

Rotate helper functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint8_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_rotr_8 ( uint8_t value , unsigned int rot )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_rotr_8`](../random.lm2#L1752):**

```lm2
random\pcg_c\pcg_rotr_8(input_value input_rot)
```

**Implementation in header:** [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62) · [LMX adapter: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744)

Source: [pcg_variants.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-58) · [LMX adapter: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744) · [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62) · [LMX adapter: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:62 (pcg-c: pcg_rotr_8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62) · [LMX adapter: random.lm2:1744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744)


<a id="method-capi_fb6f0fc357e43c28"></a>
## `pcg_setseq_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_128_advance_r ( struct pcg_state_setseq_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_128_advance_r`](../random.lm2#L1441):**

```lm2
random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657) · [LMX adapter: random.lm2:1435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1435)

Source: [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657) · [LMX adapter: random.lm2:1435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1435)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:657 (pcg-c: pcg_setseq_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657) · [LMX adapter: random.lm2:1435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1435)


<a id="method-capi_1074f7f1a48f2ea6"></a>
## `pcg_setseq_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L1465):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

Source: [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1994 (pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)


<a id="method-capi_1e3ad047327b06f9"></a>
## `pcg_setseq_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_rxs_m_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_rxs_m_64_random_r`](../random.lm2#L2288):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

Source: [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1985 (pcg-c: pcg_setseq_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)


<a id="method-capi_36fe166bf0766b61"></a>
## `pcg_setseq_128_rxs_m_xs_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L1425):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762) · [LMX adapter: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

Source: [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762) · [LMX adapter: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1762 (pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762) · [LMX adapter: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)


<a id="method-capi_d6593826ea017c60"></a>
## `pcg_setseq_128_rxs_m_xs_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_rxs_m_xs_128_random_r`](../random.lm2#L2274):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753) · [LMX adapter: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

Source: [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753) · [LMX adapter: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1753 (pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753) · [LMX adapter: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)


<a id="method-capi_4345d1718715cb60"></a>
## `pcg_setseq_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |
| `initseq` | `pcg128_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_128_srandom_r ( struct pcg_state_setseq_128 * rng , pcg128_t initstate , pcg128_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_128_srandom_r`](../random.lm2#L1453):**

```lm2
random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
```

**Implementation in header:** [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830) · [LMX adapter: random.lm2:1446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1446)

Source: [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830) · [LMX adapter: random.lm2:1446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1446)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:830 (pcg-c: pcg_setseq_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830) · [LMX adapter: random.lm2:1446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1446)


<a id="method-capi_386edb8b2808683a"></a>
## `pcg_setseq_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_128_step_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_128_step_r`](../random.lm2#L2311):**

```lm2
random\pcg_c\pcg_setseq_128_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650) · [LMX adapter: random.lm2:2307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2307)

Source: [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650) · [LMX adapter: random.lm2:2307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2307)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:650 (pcg-c: pcg_setseq_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650) · [LMX adapter: random.lm2:2307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2307)


<a id="method-capi_44af70dac4e90a67"></a>
## `pcg_setseq_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1471):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

Source: [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1405 (pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)


<a id="method-capi_d9da785e03a8d3d0"></a>
## `pcg_setseq_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rr_64_random_r`](../random.lm2#L2293):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

Source: [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1396 (pcg-c: pcg_setseq_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)


<a id="method-capi_7310bb1a8058bac8"></a>
## `pcg_setseq_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1477):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

Source: [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1094 (pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)


<a id="method-capi_7bb626169480575f"></a>
## `pcg_setseq_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rs_64_random_r`](../random.lm2#L2298):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

Source: [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1085 (pcg-c: pcg_setseq_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)


<a id="method-capi_c58a2a71bd63f583"></a>
## `pcg_setseq_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1483):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

Source: [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2194 (pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194) · [LMX adapter: random.lm2:1458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)


<a id="method-capi_c7a03c1ec5b081a6"></a>
## `pcg_setseq_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsl_rr_64_random_r`](../random.lm2#L2303):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

Source: [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2185 (pcg-c: pcg_setseq_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185) · [LMX adapter: random.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)


<a id="method-capi_a7f1ebc8b6bea40a"></a>
## `pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L1431):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360) · [LMX adapter: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

Source: [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360) · [LMX adapter: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2360 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360) · [LMX adapter: random.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)


<a id="method-capi_1ce9daa6b8d090b5"></a>
## `pcg_setseq_128_xsl_rr_rr_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L2279):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351) · [LMX adapter: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

Source: [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351) · [LMX adapter: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2351 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351) · [LMX adapter: random.lm2:2269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)


<a id="method-capi_f3b806ff95a1aed8"></a>
## `pcg_setseq_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_16_advance_r ( struct pcg_state_setseq_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_16_advance_r`](../random.lm2#L1505):**

```lm2
random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497) · [LMX adapter: random.lm2:1499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1499)

Source: [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497) · [LMX adapter: random.lm2:1499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1499)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:497 (pcg-c: pcg_setseq_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497) · [LMX adapter: random.lm2:1499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1499)


<a id="method-capi_0f74905c382ddc8b"></a>
## `pcg_setseq_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1529):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

<a id="worked-capi_0f74905c382ddc8b"></a>
**LMX example · `pcg_setseq_16_rxs_m_8_boundedrand_r`**

Compare the result of `pcg_setseq_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(rng bound)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

Source: [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1934 (pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)


<a id="method-capi_db8d67e833c630e5"></a>
## `pcg_setseq_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_rxs_m_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_rxs_m_8_random_r`](../random.lm2#L2330):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
```

<a id="worked-capi_db8d67e833c630e5"></a>
**LMX example · `pcg_setseq_16_rxs_m_8_random_r`**

Compare the result of `pcg_setseq_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(rng)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

Source: [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1926 (pcg-c: pcg_setseq_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)


<a id="method-capi_3cc90009c1248fae"></a>
## `pcg_setseq_16_rxs_m_xs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L1495):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700) · [LMX adapter: random.lm2:1488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1488)

Source: [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700) · [LMX adapter: random.lm2:1488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1488)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1700 (pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700) · [LMX adapter: random.lm2:1488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1488)


<a id="method-capi_9917aa21848abd92"></a>
## `pcg_setseq_16_rxs_m_xs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_16_rxs_m_xs_16_random_r`](../random.lm2#L2321):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692) · [LMX adapter: random.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2316)

Source: [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692) · [LMX adapter: random.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1692 (pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692) · [LMX adapter: random.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2316)


<a id="method-capi_9666adc5c84cba8f"></a>
## `pcg_setseq_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint16_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_16_srandom_r ( struct pcg_state_setseq_16 * rng , uint16_t initstate , uint16_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_16_srandom_r`](../random.lm2#L1517):**

```lm2
random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
```

**Implementation in header:** [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724) · [LMX adapter: random.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1510)

Source: [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724) · [LMX adapter: random.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1510)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:724 (pcg-c: pcg_setseq_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724) · [LMX adapter: random.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1510)


<a id="method-capi_2dbdcb9375b0cf96"></a>
## `pcg_setseq_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_16_step_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_16_step_r`](../random.lm2#L2348):**

```lm2
random\pcg_c\pcg_setseq_16_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492) · [LMX adapter: random.lm2:2344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2344)

Source: [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492) · [LMX adapter: random.lm2:2344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2344)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:492 (pcg-c: pcg_setseq_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492) · [LMX adapter: random.lm2:2344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2344)


<a id="method-capi_d8c302c078c50d78"></a>
## `pcg_setseq_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1535):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

Source: [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1343 (pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)


<a id="method-capi_36c6e3955e48cd84"></a>
## `pcg_setseq_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rr_8_random_r`](../random.lm2#L2335):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

Source: [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1335 (pcg-c: pcg_setseq_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)


<a id="method-capi_1115b67dc4f4daf6"></a>
## `pcg_setseq_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1541):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

Source: [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1032 (pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032) · [LMX adapter: random.lm2:1522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)


<a id="method-capi_828aa695ecd56059"></a>
## `pcg_setseq_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rs_8_random_r`](../random.lm2#L2340):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

Source: [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1024 (pcg-c: pcg_setseq_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024) · [LMX adapter: random.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)


<a id="method-capi_f6815fc60ccf204c"></a>
## `pcg_setseq_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_32_advance_r ( struct pcg_state_setseq_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_32_advance_r`](../random.lm2#L1587):**

```lm2
random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545) · [LMX adapter: random.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1581)

Source: [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545) · [LMX adapter: random.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1581)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:545 (pcg-c: pcg_setseq_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545) · [LMX adapter: random.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1581)


<a id="method-capi_0977ea334dbdc8bf"></a>
## `pcg_setseq_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1553):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

Source: [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1953 (pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)


<a id="method-capi_1aae5abebec41f39"></a>
## `pcg_setseq_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_rxs_m_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_rxs_m_16_random_r`](../random.lm2#L2358):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

Source: [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1945 (pcg-c: pcg_setseq_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)


<a id="method-capi_e60e5e0bff393dff"></a>
## `pcg_setseq_32_rxs_m_xs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1577):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720) · [LMX adapter: random.lm2:1570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1570)

Source: [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720) · [LMX adapter: random.lm2:1570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1570)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1720 (pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720) · [LMX adapter: random.lm2:1570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1570)


<a id="method-capi_f8b5b23420d6496a"></a>
## `pcg_setseq_32_rxs_m_xs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2377):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712) · [LMX adapter: random.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2372)

Source: [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712) · [LMX adapter: random.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2372)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1712 (pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712) · [LMX adapter: random.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2372)


<a id="method-capi_f18e28abf138b9db"></a>
## `pcg_setseq_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint32_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_32_srandom_r ( struct pcg_state_setseq_32 * rng , uint32_t initstate , uint32_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_32_srandom_r`](../random.lm2#L1599):**

```lm2
random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
```

**Implementation in header:** [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757) · [LMX adapter: random.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1592)

Source: [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757) · [LMX adapter: random.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1592)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:757 (pcg-c: pcg_setseq_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757) · [LMX adapter: random.lm2:1592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1592)


<a id="method-capi_3c8105777190659a"></a>
## `pcg_setseq_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_32_step_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_32_step_r`](../random.lm2#L2385):**

```lm2
random\pcg_c\pcg_setseq_32_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540) · [LMX adapter: random.lm2:2381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2381)

Source: [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540) · [LMX adapter: random.lm2:2381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2381)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:540 (pcg-c: pcg_setseq_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540) · [LMX adapter: random.lm2:2381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2381)


<a id="method-capi_c5525100d130cb68"></a>
## `pcg_setseq_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1559):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

Source: [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1363 (pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)


<a id="method-capi_be263e99412a18e7"></a>
## `pcg_setseq_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rr_16_random_r`](../random.lm2#L2363):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

Source: [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1355 (pcg-c: pcg_setseq_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)


<a id="method-capi_c515d2fbd2c59c89"></a>
## `pcg_setseq_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1565):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

Source: [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1052 (pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052) · [LMX adapter: random.lm2:1546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)


<a id="method-capi_9758ef78d9119c61"></a>
## `pcg_setseq_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rs_16_random_r`](../random.lm2#L2368):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

Source: [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1044 (pcg-c: pcg_setseq_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044) · [LMX adapter: random.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)


<a id="method-capi_567e0a12ff144f9b"></a>
## `pcg_setseq_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_64_advance_r ( struct pcg_state_setseq_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_64_advance_r`](../random.lm2#L1657):**

```lm2
random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593) · [LMX adapter: random.lm2:1651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1651)

Source: [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593) · [LMX adapter: random.lm2:1651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1651)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:593 (pcg-c: pcg_setseq_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593) · [LMX adapter: random.lm2:1651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1651)


<a id="method-capi_de7fbee6a5ef8cb0"></a>
## `pcg_setseq_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1611):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

Source: [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1972 (pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)


<a id="method-capi_1e892625cefd4c06"></a>
## `pcg_setseq_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_rxs_m_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_rxs_m_32_random_r`](../random.lm2#L2395):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

Source: [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1964 (pcg-c: pcg_setseq_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)


<a id="method-capi_7f160badbf351733"></a>
## `pcg_setseq_64_rxs_m_xs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1641):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740) · [LMX adapter: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

Source: [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740) · [LMX adapter: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1740 (pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740) · [LMX adapter: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)


<a id="method-capi_0f124a7d240347c6"></a>
## `pcg_setseq_64_rxs_m_xs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2419):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732) · [LMX adapter: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

Source: [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732) · [LMX adapter: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1732 (pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732) · [LMX adapter: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)


<a id="method-capi_46c6b8f65765acb1"></a>
## `pcg_setseq_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint64_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_64_srandom_r ( struct pcg_state_setseq_64 * rng , uint64_t initstate , uint64_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_64_srandom_r`](../random.lm2#L1669):**

```lm2
random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
```

**Implementation in header:** [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790) · [LMX adapter: random.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1662)

Source: [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790) · [LMX adapter: random.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1662)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:790 (pcg-c: pcg_setseq_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790) · [LMX adapter: random.lm2:1662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1662)


<a id="method-capi_e232ab3a1ce16dd6"></a>
## `pcg_setseq_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_64_step_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_64_step_r`](../random.lm2#L2432):**

```lm2
random\pcg_c\pcg_setseq_64_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588) · [LMX adapter: random.lm2:2428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2428)

Source: [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588) · [LMX adapter: random.lm2:2428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2428)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:588 (pcg-c: pcg_setseq_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588) · [LMX adapter: random.lm2:2428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2428)


<a id="method-capi_f0d444d7d4a762b2"></a>
## `pcg_setseq_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1617):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

Source: [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1383 (pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

<a id="scenario-pcg-six-sided-die"></a>
**A die without modulo bias**

Simulate six die rolls with PCG initialized to state 42 and stream 54. boundedrand_r selects 0 through 5 by rejecting the excess part of the source range; adding one produces faces 1 through 6.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/random.lm2"

PcgSixSidedDie:
    return: int
    run:
        random\pcg_c\struct_pcg_state_setseq_64: generator
        [6]uint32_t: expected := [4, 4, 3, 2, 2, 5]
        random\pcg_setseq_64_srandom_r(@generator 42 54)
        int: i := 0
        while: i < 6
            uint32_t: face := 1 + random\pcg_setseq_64_xsh_rr_32_boundedrand_r(@generator 6)
            Standard\assert(face >= 1)
            Standard\assert(face <= 6)
            Standard\assert(face = expected[i])
            i := i + 1
        Standard\puts("die rolls = 4, 4, 3, 2, 2, 5")
        return: 0
```

This reproducible experiment yields 4,4,3,2,2,5. The checks verify both the exact sequence and the allowed range.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7f3ece29f5af3379"></a>
## `pcg_setseq_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rr_32_random_r`](../random.lm2#L2400):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

Source: [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1375 (pcg-c: pcg_setseq_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

<a id="scenario-pcg-repeatable-sequence"></a>
**A reproducible random sequence**

Initialize two PCG generators with state 42 and stream number 54. Draw six 32-bit values from each and compare them. Also check the first two values against fixed reference numbers.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/random.lm2"

PcgRepeatableSequence:
    return: int
    run:
        random\pcg_c\struct_pcg_state_setseq_64: first second
        [6]uint32_t: sequence
        random\pcg_setseq_64_srandom_r(@first 42 54)
        random\pcg_setseq_64_srandom_r(@second 42 54)
        int: i := 0
        while: i < 6
            sequence[i] := random\pcg_setseq_64_xsh_rr_32_random_r(@first)
            Standard\assert(sequence[i] = random\pcg_setseq_64_xsh_rr_32_random_r(@second))
            i := i + 1
        Standard\assert(sequence[0] = 2707161783)
        Standard\assert(sequence[1] = 2068313097)
        Standard\puts("repeatable prefix = 2707161783, 2068313097")
        return: 0
```

Both generators produce the same sequence, starting with 2,707,161,783 and 2,068,313,097. Saving the initialization pair makes a randomized experiment reproducible.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.lm3&lang=en&ref=main#line-1)


<a id="method-capi_9ecd49ff11f185a4"></a>
## `pcg_setseq_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1623):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

Source: [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1072 (pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)


<a id="method-capi_42ab6e6f1c355ff0"></a>
## `pcg_setseq_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rs_32_random_r`](../random.lm2#L2405):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

Source: [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1064 (pcg-c: pcg_setseq_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)


<a id="method-capi_1187d13081d675ec"></a>
## `pcg_setseq_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1629):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

Source: [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2172 (pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172) · [LMX adapter: random.lm2:1604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)


<a id="method-capi_29ca632a6853e939"></a>
## `pcg_setseq_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsl_rr_32_random_r`](../random.lm2#L2410):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

Source: [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2164 (pcg-c: pcg_setseq_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164) · [LMX adapter: random.lm2:2390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)


<a id="method-capi_6522081f0390abed"></a>
## `pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1647):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338) · [LMX adapter: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

Source: [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338) · [LMX adapter: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2338 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338) · [LMX adapter: random.lm2:1634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)


<a id="method-capi_598626ceda32126a"></a>
## `pcg_setseq_64_xsl_rr_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2424):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330) · [LMX adapter: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

Source: [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330) · [LMX adapter: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2330 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330) · [LMX adapter: random.lm2:2414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)


<a id="method-capi_ba3a420e673fe4d9"></a>
## `pcg_setseq_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_8_advance_r ( struct pcg_state_setseq_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_8_advance_r`](../random.lm2#L1691):**

```lm2
random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449) · [LMX adapter: random.lm2:1685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1685)

Source: [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449) · [LMX adapter: random.lm2:1685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1685)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:449 (pcg-c: pcg_setseq_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449) · [LMX adapter: random.lm2:1685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1685)


<a id="method-capi_5afe2d7bd8862f41"></a>
## `pcg_setseq_8_rxs_m_xs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_setseq_8 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1681):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680) · [LMX adapter: random.lm2:1674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1674)

Source: [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680) · [LMX adapter: random.lm2:1674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1674)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1680 (pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680) · [LMX adapter: random.lm2:1674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1674)


<a id="method-capi_8e1987c97a9fcb15"></a>
## `pcg_setseq_8_rxs_m_xs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_random_r ( struct pcg_state_setseq_8 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2442):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672) · [LMX adapter: random.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2437)

Source: [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672) · [LMX adapter: random.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2437)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1672 (pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672) · [LMX adapter: random.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2437)


<a id="method-capi_d93c106b0cf1558c"></a>
## `pcg_setseq_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint8_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_8_srandom_r ( struct pcg_state_setseq_8 * rng , uint8_t initstate , uint8_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_8_srandom_r`](../random.lm2#L1703):**

```lm2
random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
```

**Implementation in header:** [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691) · [LMX adapter: random.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1696)

Source: [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691) · [LMX adapter: random.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1696)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:691 (pcg-c: pcg_setseq_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691) · [LMX adapter: random.lm2:1696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1696)


<a id="method-capi_ef957a575cb0001c"></a>
## `pcg_setseq_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_8_step_r ( struct pcg_state_setseq_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_8_step_r`](../random.lm2#L2450):**

```lm2
random\pcg_c\pcg_setseq_8_step_r(input_rng)
```

<a id="worked-capi_ef957a575cb0001c"></a>
**LMX example · `pcg_setseq_8_step_r`**

Call `pcg_setseq_8_step_r` only after a settings change.

```lm2
if: settingsChanged
    random\pcg_c\pcg_setseq_8_step_r(rng)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444) · [LMX adapter: random.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2446)

Source: [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444) · [LMX adapter: random.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2446)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:444 (pcg-c: pcg_setseq_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444) · [LMX adapter: random.lm2:2446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2446)


<a id="method-capi_69deb3aedcc47a74"></a>
## `pcg_unique_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_128_advance_r`](../random.lm2#L859):**

```lm2
random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

Source: [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:641 (pcg-c: pcg_unique_128_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641) · [LMX adapter: random.lm2:841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)


<a id="method-capi_b3926941df6583a1"></a>
## `pcg_unique_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_rxs_m_64_boundedrand_r`](../random.lm2#L941):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1914 (pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_ace26f722be6be78"></a>
## `pcg_unique_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_rxs_m_64_random_r`](../random.lm2#L1923):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1906 (pcg-c: pcg_unique_128_rxs_m_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_b1749c95b267bf05"></a>
## `pcg_unique_128_rxs_m_xs_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L831):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

Source: [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1660 (pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)


<a id="method-capi_687725c376c067dd"></a>
## `pcg_unique_128_rxs_m_xs_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_rxs_m_xs_128_random_r`](../random.lm2#L1869):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

Source: [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1651 (pcg-c: pcg_unique_128_rxs_m_xs_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)


<a id="method-capi_7f19bad2b739a529"></a>
## `pcg_unique_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_128_srandom_r`](../random.lm2#L881):**

```lm2
random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

Source: [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:819 (pcg-c: pcg_unique_128_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819) · [LMX adapter: random.lm2:863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)


<a id="method-capi_c2fffa71ec2e9b86"></a>
## `pcg_unique_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_128_step_r`](../random.lm2#L1956):**

```lm2
random\pcg_c\pcg_unique_128_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

Source: [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:633 (pcg-c: pcg_unique_128_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633) · [LMX adapter: random.lm2:1942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)


<a id="method-capi_48953b1ad160dd24"></a>
## `pcg_unique_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../random.lm2#L947):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1323 (pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_a2a3164ab737df18"></a>
## `pcg_unique_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rr_64_random_r`](../random.lm2#L1928):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1314 (pcg-c: pcg_unique_128_xsh_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_07f0d0750f8328ef"></a>
## `pcg_unique_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../random.lm2#L953):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1012 (pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_343d22021f071ed6"></a>
## `pcg_unique_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rs_64_random_r`](../random.lm2#L1933):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1003 (pcg-c: pcg_unique_128_xsh_rs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_e125e4e3b8c89c8c"></a>
## `pcg_unique_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../random.lm2#L959):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

Source: [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2151 (pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151) · [LMX adapter: random.lm2:886](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)


<a id="method-capi_21f5ebf28e82bc49"></a>
## `pcg_unique_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsl_rr_64_random_r`](../random.lm2#L1938):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

Source: [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2142 (pcg-c: pcg_unique_128_xsl_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142) · [LMX adapter: random.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)


<a id="method-capi_4a766cefb7bebd84"></a>
## `pcg_unique_128_xsl_rr_rr_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L837):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

Source: [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2317 (pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317) · [LMX adapter: random.lm2:812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)


<a id="method-capi_41b45c27e0f3708b"></a>
## `pcg_unique_128_xsl_rr_rr_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_xsl_rr_rr_128_random_r`](../random.lm2#L1874):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

Source: [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2308 (pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308) · [LMX adapter: random.lm2:1854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)


<a id="method-capi_c1e9a8ea276336ee"></a>
## `pcg_unique_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_16_advance_r`](../random.lm2#L999):**

```lm2
random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

Source: [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:485 (pcg-c: pcg_unique_16_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485) · [LMX adapter: random.lm2:981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)


<a id="method-capi_1e5d955c16e22d2a"></a>
## `pcg_unique_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_rxs_m_8_boundedrand_r`](../random.lm2#L1069):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

<a id="worked-capi_1e5d955c16e22d2a"></a>
**LMX example · `pcg_unique_16_rxs_m_8_boundedrand_r`**

Compare the result of `pcg_unique_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(rng bound)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1858 (pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_0fb0e028e13e6874"></a>
## `pcg_unique_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_rxs_m_8_random_r`](../random.lm2#L2013):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
```

<a id="worked-capi_0fb0e028e13e6874"></a>
**LMX example · `pcg_unique_16_rxs_m_8_random_r`**

Compare the result of `pcg_unique_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

```lm2
uint8_t: observed := random\pcg_c\pcg_unique_16_rxs_m_8_random_r(rng)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1851 (pcg-c: pcg_unique_16_rxs_m_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_5aa23bf7b163f1ea"></a>
## `pcg_unique_16_rxs_m_xs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L977):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601) · [LMX adapter: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

Source: [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601) · [LMX adapter: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1601 (pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601) · [LMX adapter: random.lm2:964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)


<a id="method-capi_7fd1b4c759f962f3"></a>
## `pcg_unique_16_rxs_m_xs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_16_rxs_m_xs_16_random_r`](../random.lm2#L1971):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593) · [LMX adapter: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

Source: [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593) · [LMX adapter: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1593 (pcg-c: pcg_unique_16_rxs_m_xs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593) · [LMX adapter: random.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)


<a id="method-capi_73398861602c3366"></a>
## `pcg_unique_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_16_srandom_r`](../random.lm2#L1021):**

```lm2
random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

Source: [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:715 (pcg-c: pcg_unique_16_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715) · [LMX adapter: random.lm2:1003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)


<a id="method-capi_6a256a82f3f2c9d2"></a>
## `pcg_unique_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_16_step_r`](../random.lm2#L2041):**

```lm2
random\pcg_c\pcg_unique_16_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

Source: [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:479 (pcg-c: pcg_unique_16_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479) · [LMX adapter: random.lm2:2027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)


<a id="method-capi_606957d4d1bf22b4"></a>
## `pcg_unique_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1075):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1266 (pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_41925012425037b2"></a>
## `pcg_unique_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rr_8_random_r`](../random.lm2#L2018):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1259 (pcg-c: pcg_unique_16_xsh_rr_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_4231db207c6da996"></a>
## `pcg_unique_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1081):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

Source: [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:955 (pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955) · [LMX adapter: random.lm2:1026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)


<a id="method-capi_b253331a369dae01"></a>
## `pcg_unique_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rs_8_random_r`](../random.lm2#L2023):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

Source: [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:948 (pcg-c: pcg_unique_16_xsh_rs_8_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948) · [LMX adapter: random.lm2:1975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)


<a id="method-capi_f540f6cf940007db"></a>
## `pcg_unique_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_32_advance_r`](../random.lm2#L1181):**

```lm2
random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

Source: [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:533 (pcg-c: pcg_unique_32_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533) · [LMX adapter: random.lm2:1163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)


<a id="method-capi_d305b0cbd0455956"></a>
## `pcg_unique_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_rxs_m_16_boundedrand_r`](../random.lm2#L1129):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1876 (pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_5ffe36aabe0f37a9"></a>
## `pcg_unique_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_rxs_m_16_random_r`](../random.lm2#L2081):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1869 (pcg-c: pcg_unique_32_rxs_m_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_668eda75048321f9"></a>
## `pcg_unique_32_rxs_m_xs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1159):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620) · [LMX adapter: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

Source: [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620) · [LMX adapter: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1620 (pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620) · [LMX adapter: random.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)


<a id="method-capi_200e15fa28cc0978"></a>
## `pcg_unique_32_rxs_m_xs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_32_rxs_m_xs_32_random_r`](../random.lm2#L2105):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612) · [LMX adapter: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

Source: [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612) · [LMX adapter: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1612 (pcg-c: pcg_unique_32_rxs_m_xs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612) · [LMX adapter: random.lm2:2095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)


<a id="method-capi_2f9e73c4eb0ba821"></a>
## `pcg_unique_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_32_srandom_r`](../random.lm2#L1203):**

```lm2
random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

Source: [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:748 (pcg-c: pcg_unique_32_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748) · [LMX adapter: random.lm2:1185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)


<a id="method-capi_f3043c8df4332114"></a>
## `pcg_unique_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_32_step_r`](../random.lm2#L2123):**

```lm2
random\pcg_c\pcg_unique_32_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

Source: [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:527 (pcg-c: pcg_unique_32_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527) · [LMX adapter: random.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)


<a id="method-capi_d41b02514baf51e7"></a>
## `pcg_unique_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1135):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1284 (pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_c754f0c1421617b6"></a>
## `pcg_unique_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rr_16_random_r`](../random.lm2#L2086):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1277 (pcg-c: pcg_unique_32_xsh_rr_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_81d93aa7abd3d269"></a>
## `pcg_unique_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1141):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

Source: [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:973 (pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973) · [LMX adapter: random.lm2:1086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)


<a id="method-capi_0003c362653ff32c"></a>
## `pcg_unique_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rs_16_random_r`](../random.lm2#L2091):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

Source: [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:966 (pcg-c: pcg_unique_32_xsh_rs_16_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966) · [LMX adapter: random.lm2:2046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)


<a id="method-capi_39209439ad62d786"></a>
## `pcg_unique_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_64_advance_r`](../random.lm2#L1333):**

```lm2
random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

Source: [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:581 (pcg-c: pcg_unique_64_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581) · [LMX adapter: random.lm2:1315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)


<a id="method-capi_181149d1bb34a207"></a>
## `pcg_unique_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_rxs_m_32_boundedrand_r`](../random.lm2#L1263):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1894 (pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_a0e836d96266bb17"></a>
## `pcg_unique_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_rxs_m_32_random_r`](../random.lm2#L2174):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1887 (pcg-c: pcg_unique_64_rxs_m_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_bccbdb40d991011f"></a>
## `pcg_unique_64_rxs_m_xs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1305):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

Source: [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1639 (pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)


<a id="method-capi_2ed62443c2af5792"></a>
## `pcg_unique_64_rxs_m_xs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_rxs_m_xs_64_random_r`](../random.lm2#L2209):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

Source: [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1631 (pcg-c: pcg_unique_64_rxs_m_xs_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)


<a id="method-capi_2701047ef2719977"></a>
## `pcg_unique_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_64_srandom_r`](../random.lm2#L1355):**

```lm2
random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

Source: [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:781 (pcg-c: pcg_unique_64_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781) · [LMX adapter: random.lm2:1337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)


<a id="method-capi_231b7725c74f1aaf"></a>
## `pcg_unique_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_64_step_r`](../random.lm2#L2232):**

```lm2
random\pcg_c\pcg_unique_64_step_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

Source: [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:575 (pcg-c: pcg_unique_64_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575) · [LMX adapter: random.lm2:2218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)


<a id="method-capi_20bf3fc909614362"></a>
## `pcg_unique_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1269):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1302 (pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_f6085746025dfd64"></a>
## `pcg_unique_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rr_32_random_r`](../random.lm2#L2179):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1295 (pcg-c: pcg_unique_64_xsh_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_eab368e6577f7a93"></a>
## `pcg_unique_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1275):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:991 (pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_dfb0c29775d6ec81"></a>
## `pcg_unique_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rs_32_random_r`](../random.lm2#L2184):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:984 (pcg-c: pcg_unique_64_xsh_rs_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_daea004da0a17b21"></a>
## `pcg_unique_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1281):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

Source: [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2130 (pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130) · [LMX adapter: random.lm2:1208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)


<a id="method-capi_492c61ae407faf76"></a>
## `pcg_unique_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsl_rr_32_random_r`](../random.lm2#L2189):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

Source: [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2123 (pcg-c: pcg_unique_64_xsl_rr_32_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123) · [LMX adapter: random.lm2:2128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)


<a id="method-capi_21511586ac55e9c2"></a>
## `pcg_unique_64_xsl_rr_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1311):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

**Implementation in header:** [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

Source: [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2296 (pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296) · [LMX adapter: random.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)


<a id="method-capi_3e9c4cccb29354b5"></a>
## `pcg_unique_64_xsl_rr_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_xsl_rr_rr_64_random_r`](../random.lm2#L2214):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
```

**Implementation in header:** [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

Source: [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2288 (pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288) · [LMX adapter: random.lm2:2193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)


<a id="method-capi_e2a529dfc44bc698"></a>
## `pcg_unique_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_8_advance_r`](../random.lm2#L1389):**

```lm2
random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
```

**Implementation in header:** [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

Source: [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:438 (pcg-c: pcg_unique_8_advance_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438) · [LMX adapter: random.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)


<a id="method-capi_64d9de1ae5a3d874"></a>
## `pcg_unique_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_8_srandom_r`](../random.lm2#L1413):**

```lm2
random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
```

**Implementation in header:** [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

Source: [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:683 (pcg-c: pcg_unique_8_srandom_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683) · [LMX adapter: random.lm2:1393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)


<a id="method-capi_582a1125e29160ce"></a>
## `pcg_unique_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_8_step_r`](../random.lm2#L2264):**

```lm2
random\pcg_c\pcg_unique_8_step_r(input_rng)
```

<a id="worked-capi_582a1125e29160ce"></a>
**LMX example · `pcg_unique_8_step_r`**

Count calls to `pcg_unique_8_step_r` while processing the next item.

```lm2
if: hasItem
    random\pcg_c\pcg_unique_8_step_r(rng)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header:** [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

Source: [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:432 (pcg-c: pcg_unique_8_step_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432) · [LMX adapter: random.lm2:2248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)
