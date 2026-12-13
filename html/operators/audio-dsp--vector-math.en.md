# Vector and matrix calculations

Vector and matrix calculations — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A dot product reduces a pair of vectors to one value; vector arithmetic retains a set of elements; matrix multiplication sums products over the shared dimension. The selected family specifies dimensions and real or complex types.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) · [Example](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4768) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Multiplying two matrices

This uses liquid-dsp's `matrixf_mul`. The caller prepares three native `float` buffers and keeps them alive until the call returns.

| Arguments | Meaning |
| --- | --- |
| `x` | Input matrix with `rows × inner` elements. |
| `y` | Input matrix with `inner × columns` elements. |
| `z` | Separate writable storage for `rows × columns` result elements. |
| `rows`, `inner`, `columns` | Matrix dimensions in elements; the call uses the same shared dimension for both inputs. |

```lm2
MatrixProduct:
    @float: x
    @float: y
    @float: z
    uint: rows
    uint: inner
    uint: columns
    return: int
    run:
        return: audio\dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

For example, a 2 × 3 matrix multiplied by a 3 × 4 matrix gives a 2 × 4 matrix. The common dimension `inner` is 3. Reserve room for eight numbers in `z`. The method returns a status code.

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498) · [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

<a id="purpose-vector-math"></a>
## Vector and matrix calculations


<a id="family-dsp-dotprod"></a>
### Dot products

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_x`, `_n` | Two input vectors of length `_n`; a `dotprod` object retains coefficients `_v` and applies them to `_x`. |
| `_y` | Destination for the single real or complex dot-product result. |
| `_select` | Selects the dot-product implementation. |

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6345)

  Copy object including all internal objects and state

  **Call shape [`dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6345):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_copy(input__q)
  ```

  <a id="worked-capi_16df1114383b8a79"></a>
  **LMX example · `dotprod_cccf_copy`**

  Collect the inputs of `dotprod_cccf_copy` in one method description.

  ```lm2
  ReadDotprodCccfCopy:
      audio\dsp\liquid_dsp\dotprod_cccf: _q
      return: audio\dsp\liquid_dsp\dotprod_cccf
      run:
          return: audio\dsp\liquid_dsp\dotprod_cccf_copy(_q)
  ```

  Calling `run` yields a `dotprod_cccf` value that another method of the same input type can receive.

  **C implementation:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-216)

  Source: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1378) · [LMX adapter: audio.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6339) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16df1114383b8a79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:6339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6339)

- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22529)

  Create vector dot product object

  **Call shape [`dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22529):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create(input__v input__n)
  ```

  **C implementation:** [dotprod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-178)

  Source: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1345) · [LMX adapter: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22521) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1840aa0da0d828df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22521)

- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L22536)

  Create vector dot product object with time-reversed coefficients

  **Call shape [`dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L22536):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create_rev(input__v input__n)
  ```

  **C implementation:** [dotprod.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-185)

  Source: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1351) · [LMX adapter: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22521) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b5e517f46d0f72e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_create_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22521)

- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6355)

  Destroy dotprod object, freeing all internal memory

  **Call shape [`dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6355):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_destroy(input__q)
  ```

  **C implementation:** [dotprod.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-253)

  Source: [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1381) · [LMX adapter: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6349) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6349)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6e015e7c706ab4b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6349)

- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12205)

  Execute dot product on an input array

  **Call shape [`dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12205):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_execute(input__q input__x input__y)
  ```

  **C implementation:** [dotprod.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-313)

  Source: [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1396) · [LMX adapter: audio.lm2:12195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12195) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12195)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8361ba040c1555a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12195)

- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6361)

  Print dotprod object internals to standard output

  **Call shape [`dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6361):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_print(input__q)
  ```

  **C implementation:** [dotprod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-269)

  Source: [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1384) · [LMX adapter: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6349) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6349)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb5999d1b628cdac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:6349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6349)

- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12221)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked.

  **Call shape [`dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12221):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate(input__q input__v input__n)
  ```

  **C implementation:** [dotprod.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-195)

  Source: [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1357) · [LMX adapter: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12210) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12210)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9eb97515cfbed8f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12210)

- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12231)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked. Filter coefficients are stored in reverse order.

  **Call shape [`dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12231):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate_rev(input__q input__v input__n)
  ```

  **C implementation:** [dotprod.proto.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-207)

  Source: [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1367) · [LMX adapter: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12210) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12210)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33073f3205bfebe1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_recreate_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12210)

- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L22391)

  Run dot product without creating object. This is less efficient than creating the object as it is an unoptimized portable implementation that doesn't take advantage of processor extensions. It is meant to provide a baseline for performance comparison and a convenient way to invoke a dot product operation when fast operation is not necessary.

  **Call shape [`dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L22391):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run(input__v input__x input__n input__y)
  ```

  **C implementation:** [dotprod.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-67)

  Source: [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1318) · [LMX adapter: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22377) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_979b227a12150fa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22377)

- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L22401)

  This provides the same unoptimized operation as the 'run()' method above, but with the loop unrolled by a factor of 4. It is marginally faster than 'run()' without unrolling the loop.

  **Call shape [`dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L22401):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run4(input__v input__x input__n input__y)
  ```

  **C implementation:** [dotprod.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-89)

  Source: [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1333) · [LMX adapter: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22377) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22377)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40a580315d5c6e74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_run4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:22377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22377)

- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12190)

  Select runtime execution method. This is set automatically during object creation; however pulling this to a public method allows the user to override automatic selection and simplifies internal testing.

  **Call shape [`dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12190):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_runtime_select(input__q input__select)
  ```

  **C implementation:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-276)

  Source: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1387) · [LMX adapter: audio.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12181) · [liquid.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12181)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b616cdacc792dcba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1409 (liquid_dsp: dotprod_cccf_runtime_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1409) · [LMX adapter: audio.lm2:12181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12181)

- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6382)

  Copy object including all internal objects and state

  **Call shape [`dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6382):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_copy(input__q)
  ```

  **C implementation:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-216)

  Source: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1378) · [LMX adapter: audio.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6376) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0032745630d27d54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:6376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6376)

- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20736)

  Create vector dot product object

  **Call shape [`dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20736):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create(input__v input__n)
  ```

  **C implementation:** [dotprod_crcf.av.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-131)

  Source: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1345) · [LMX adapter: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20728) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef6d869a62afc307).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20728)

- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20743)

  Create vector dot product object with time-reversed coefficients

  **Call shape [`dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20743):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create_rev(input__v input__n)
  ```

  **C implementation:** [dotprod_crcf.av.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-137)

  Source: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1351) · [LMX adapter: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20728) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20728)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0b5ef877b6b0997).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_create_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20728)

- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6392)

  Destroy dotprod object, freeing all internal memory

  **Call shape [`dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6392):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy the structured dotprod object

  </details>

  **C implementation:** [dotprod_crcf.av.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-164)

  Source: [dotprod_crcf.av.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-163) · [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1381) · [LMX adapter: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6386)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e8e6bc4b05a633b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6386)

- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12286)

  Execute dot product on an input array

  **Call shape [`dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12286):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_execute(input__q input__x input__y)
  ```

  **C implementation:** [dotprod_crcf.av.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-187)

  Source: [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1396) · [LMX adapter: audio.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12276) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12276)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8e2fee70fa7e729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:12276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12276)

- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6398)

  Print dotprod object internals to standard output

  **Call shape [`dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6398):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print the dotprod object

  </details>

  **C implementation:** [dotprod_crcf.av.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-177)

  Source: [dotprod_crcf.av.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-176) · [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1384) · [LMX adapter: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6386)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9233f959dd955eaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:6386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6386)

- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12261)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked.

  **Call shape [`dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12261):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate(input__q input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  re-create the structured dotprod object

  </details>

  **C implementation:** [dotprod_crcf.av.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-144)

  Source: [dotprod_crcf.av.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-143) · [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1357) · [LMX adapter: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f8915aa98a9e6c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12250)

- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12271)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked. Filter coefficients are stored in reverse order.

  **Call shape [`dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12271):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate_rev(input__q input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  re-create the structured dotprod object

  </details>

  **C implementation:** [dotprod_crcf.av.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-154)

  Source: [dotprod_crcf.av.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-153) · [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1367) · [LMX adapter: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12250)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d97e342ae911170).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_recreate_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:12250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12250)

- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L20629)

  Run dot product without creating object. This is less efficient than creating the object as it is an unoptimized portable implementation that doesn't take advantage of processor extensions. It is meant to provide a baseline for performance comparison and a convenient way to invoke a dot product operation when fast operation is not necessary.

  **Call shape [`dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L20629):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run(input__v input__x input__n input__y)
  ```

  **C implementation:** [dotprod_crcf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-41)

  Source: [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1318) · [LMX adapter: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20615) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20615)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e960950f551d829).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20615)

- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20639)

  This provides the same unoptimized operation as the 'run()' method above, but with the loop unrolled by a factor of 4. It is marginally faster than 'run()' without unrolling the loop.

  **Call shape [`dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20639):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run4(input__v input__x input__n input__y)
  ```

  **C implementation:** [dotprod_crcf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-59)

  Source: [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1333) · [LMX adapter: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20615) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20615)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ef32b98218276df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_run4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:20615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20615)

- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12245)

  Select runtime execution method. This is set automatically during object creation; however pulling this to a public method allows the user to override automatic selection and simplifies internal testing.

  **Call shape [`dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12245):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_runtime_select(input__q input__select)
  ```

  **C implementation:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-276)

  Source: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1387) · [LMX adapter: audio.lm2:12236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12236) · [liquid.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:12236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12236)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eba4b0b00f45d77b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1414 (liquid_dsp: dotprod_crcf_runtime_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1414) · [LMX adapter: audio.lm2:12236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12236)

- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6419)

  Copy object including all internal objects and state

  **Call shape [`dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6419):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_copy(input__q)
  ```

  **C implementation:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-216)

  Source: [liquid.h:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1378) · [LMX adapter: audio.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6413) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6413)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e4e75e441f82f02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:6413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6413)

- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20755)

  Create vector dot product object

  **Call shape [`dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20755):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create(input__v input__n)
  ```

  **C implementation:** [dotprod_rrrf.av.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-126)

  Source: [liquid.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1345) · [LMX adapter: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20747) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d295cb8a00e0ea5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20747)

- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20762)

  Create vector dot product object with time-reversed coefficients

  **Call shape [`dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20762):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create_rev(input__v input__n)
  ```

  **C implementation:** [dotprod_rrrf.av.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-132)

  Source: [liquid.h:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1351) · [LMX adapter: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20747) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20747)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e705c36ff6dbbef6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_create_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:20747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20747)

- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6429)

  Destroy dotprod object, freeing all internal memory

  **Call shape [`dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6429):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_destroy(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  destroy the structured dotprod object

  </details>

  **C implementation:** [dotprod_rrrf.av.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-159)

  Source: [dotprod_rrrf.av.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-158) · [liquid.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1381) · [LMX adapter: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bff66a4df54e604).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6423)

- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12315)

  Execute dot product on an input array

  **Call shape [`dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12315):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_execute(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  execute vectorized structured inner dot product

  </details>

  **C implementation:** [dotprod_rrrf.av.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-182)

  Source: [dotprod_rrrf.av.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-181) · [liquid.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1396) · [LMX adapter: audio.lm2:12305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12305)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87056c5558d16768).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_execute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:12305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12305)

  <a id="scenario-more_science_three_tap_smoothing"></a>
  **Smoothing with three coefficients**

  Smooth samples [2,4,6] with weights [0.25,0.5,0.25]. A dot-product object stores the coefficients for repeated use.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/acoustic_liquid_dsp.lm2"

  ThreeTapSmoothing:
      return: int
      run:
          [3]float: weights := [0.25, 0.5, 0.25]
          [3]float: samples := [2, 4, 6]
          float: result
          audio\dsp\liquid_dsp\dotprod_rrrf: filter := audio\dsp\dotprod_rrrf_create(@weights[0] 3)
          Standard\assert(filter != 0)
          Standard\assert(audio\dsp\dotprod_rrrf_execute(filter @samples[0] @result) = LiquidDspNative\okay())
          Standard\assert(result = 4)
          Standard\assert(audio\dsp\dotprod_rrrf_destroy(filter) = LiquidDspNative\okay())
          Standard\puts("three-tap smoothed sample = 4")
          return: 0
  ```

  The result is 4: 0.25·2+0.5·4+0.25·6. The weights sum to 1, so a constant signal would retain its level.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_three_tap_smoothing.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_three_tap_smoothing.lm3&lang=en&ref=main#line-1)

- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6435)

  Print dotprod object internals to standard output

  **Call shape [`dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6435):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_print(input__q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  print the dotprod object

  </details>

  **C implementation:** [dotprod_rrrf.av.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-172)

  Source: [dotprod_rrrf.av.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-171) · [liquid.h:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1384) · [LMX adapter: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f28f782731669b4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:6423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-6423)

- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12331)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked.

  **Call shape [`dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12331):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate(input__q input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  re-create the structured dotprod object

  </details>

  **C implementation:** [dotprod_rrrf.av.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-139)

  Source: [dotprod_rrrf.av.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-138) · [liquid.h:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1357) · [LMX adapter: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12320)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6859450607f3560e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_recreate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12320)

- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12341)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked. Filter coefficients are stored in reverse order.

  **Call shape [`dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12341):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate_rev(input__q input__v input__n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  re-create the structured dotprod object

  </details>

  **C implementation:** [dotprod_rrrf.av.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-149)

  Source: [dotprod_rrrf.av.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-148) · [liquid.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1367) · [LMX adapter: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12320)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5c9352b7995f355).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_recreate_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:12320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12320)

- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L20541)

  Run dot product without creating object. This is less efficient than creating the object as it is an unoptimized portable implementation that doesn't take advantage of processor extensions. It is meant to provide a baseline for performance comparison and a convenient way to invoke a dot product operation when fast operation is not necessary.

  **Call shape [`dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L20541):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run(input__v input__x input__n input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  basic dot product

  basic dot product
  _h      :   coefficients array [size: 1 x _n]

  </details>

  **C implementation:** [dotprod_rrrf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-41)

  Source: [dotprod_rrrf.av.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-34) · [liquid.h:1318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1318) · [LMX adapter: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20527)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17e2ef6d4be10e1c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_run)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20527)

- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20551)

  This provides the same unoptimized operation as the 'run()' method above, but with the loop unrolled by a factor of 4. It is marginally faster than 'run()' without unrolling the loop.

  **Call shape [`dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20551):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run4(input__v input__x input__n input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  basic dot product, unrolling loop
  _h      :   coefficients array [size: 1 x _n]

  </details>

  **C implementation:** [dotprod_rrrf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-59)

  Source: [dotprod_rrrf.av.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-54) · [liquid.h:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1333) · [LMX adapter: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20527)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ff2a63206b27bc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_run4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:20527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20527)

- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12300)

  Select runtime execution method. This is set automatically during object creation; however pulling this to a public method allows the user to override automatic selection and simplifies internal testing.

  **Call shape [`dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12300):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_runtime_select(input__q input__select)
  ```

  **C implementation:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-276)

  Source: [liquid.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1387) · [LMX adapter: audio.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12291) · [liquid.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_78d09da735df6c4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1404 (liquid_dsp: dotprod_rrrf_runtime_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1404) · [LMX adapter: audio.lm2:12291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-12291)

- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L33659)

  compute binary dot-product between two integers

  **Call shape [`liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L33659):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod(input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  count the binary dot-product between two integers

  </details>

  **C implementation:** [byte_utilities.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-102)

  Source: [byte_utilities.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-101) · [liquid.h:10894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10894) · [LMX adapter: audio.lm2:33651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33651)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09a6e609b2a7237b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10895 (liquid_dsp: liquid_bdotprod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10895) · [LMX adapter: audio.lm2:33651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33651)

- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33698)

  compute binary dot products on 16-bit words

  **Call shape [`liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33698):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint16(input__x input__y)
  ```

  **C implementation:** [byte_utilities.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-115)

  Source: [byte_utilities.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-114) · [liquid.h:10901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10901) · [LMX adapter: audio.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33690)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18630e5c9d395cf2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10902 (liquid_dsp: liquid_bdotprod_uint16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10902) · [LMX adapter: audio.lm2:33690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33690)

- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33727)

  compute binary dot products on 32-bit words

  **Call shape [`liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33727):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint32(input__x input__y)
  ```

  **C implementation:** [byte_utilities.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-121)

  Source: [byte_utilities.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-120) · [liquid.h:10904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10904) · [LMX adapter: audio.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e52df5fd3a811ba8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10905 (liquid_dsp: liquid_bdotprod_uint32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10905) · [LMX adapter: audio.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33719)

- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L33756)

  compute binary dot products on 8-bit words

  **Call shape [`liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L33756):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint8(input__x input__y)
  ```

  **C implementation:** [byte_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-109)

  Source: [byte_utilities.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-108) · [liquid.h:10898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10898) · [LMX adapter: audio.lm2:33748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33748)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_865ac4845101a6c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:10899 (liquid_dsp: liquid_bdotprod_uint8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-10899) · [LMX adapter: audio.lm2:33748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33748)

- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L22547)

  **Call shape [`liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L22547):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqcf(input__v input__n)
  ```

  **C implementation — source variants:** [sumsq.avx.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=en#line-150) · [sumsq.avx512f.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=en#line-137) · [sumsq.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=en#line-65) · [sumsq.sse.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=en#line-165)

  Source: [liquid.h:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1426) · [LMX adapter: audio.lm2:22540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87b9825e8babf609).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1426 (liquid_dsp: liquid_sumsqcf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1426) · [LMX adapter: audio.lm2:22540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22540)

- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L20774)

  sum squared methods

  **Call shape [`liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L20774):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqf(input__v input__n)
  ```

  **C implementation — source variants:** [sumsq.avx.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=en#line-137) · [sumsq.avx512f.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=en#line-124) · [sumsq.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=en#line-36) · [sumsq.sse.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=en#line-152)

  Source: [liquid.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1419) · [LMX adapter: audio.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20766) · [liquid.h:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1423) · [LMX adapter: audio.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20766)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a66b900dca35d11c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:1423 (liquid_dsp: liquid_sumsqf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-1423) · [LMX adapter: audio.lm2:20766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20766)

<a id="family-dsp-vector"></a>
### Vector operations

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Input vector and the selected operation’s second input/output; `_n` specifies component count. |
| `_z` | Output vector for binary operations with a separate destination. |
| `_c`, `_a`, `_b` | Scalar multiplier, offset or bounds. |
| `_theta` | Complex-sample rotation angle in radians. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5995)

  compare two values (e.g. qsort), single-precision float

  **Call shape [`liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5995):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_compare_float(input__a input__b)
  ```

  <a id="worked-capi_9121422902cac25e"></a>
  **LMX example · `liquid_compare_float`**

  Compare the result of `liquid_compare_float` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\liquid_compare_float(_a _b)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [utility.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-70)

  Source: [utility.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-69) · [liquid.h:11005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11005) · [LMX adapter: audio.lm2:5987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5987)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9121422902cac25e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11006 (liquid_dsp: liquid_compare_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11006) · [LMX adapter: audio.lm2:5987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-5987)

- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L22760)

  Compute absolute value of each element: y[i] = |x[i]|

  **Call shape [`liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L22760):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_abs(input__x input__n input__y)
  ```

  **C implementation:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-111)

  Source: [liquid.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11069) · [LMX adapter: audio.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22751) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22751)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd5653cc988c683b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22751)

- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22432)

  Add each element pointwise: z[i] = x[i] + y[i]

  **Call shape [`liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22432):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_add(input__x input__y input__n input__z)
  ```

  **C implementation:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-36)

  Source: [liquid.h:11035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11035) · [LMX adapter: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22421) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8b6341e8910f27c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22421)

- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L22723)

  Add scalar to each element: y[i] = x[i] + c

  **Call shape [`liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L22723):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_addscalar(input__x input__n input__c input__y)
  ```

  **C implementation:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-63)

  Source: [liquid.h:11041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11041) · [LMX adapter: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22712) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22712)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_781d34dbc0d3cb06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_addscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22712)

- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L22747)

  Compute angle of each element: theta[i] = arg{ x[i] }

  **Call shape [`liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L22747):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_carg(input__x input__n input__theta)
  ```

  **C implementation:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-74)

  Source: [liquid.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11064) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22737) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22737)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94d4002bc95c88d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_carg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22737)

- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L21167)

  Compute complex phase rotation: x[i] = exp{j theta[i]}

  **Call shape [`liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L21167):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_cexpj(input__theta input__n input__x)
  ```

  **C implementation:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-37)

  Source: [liquid.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11059) · [LMX adapter: audio.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21158) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21158)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49ac8f4b1ab95aaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_cexpj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:21158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21158)

- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b)

  Initialize vector with scalar: x[i] = c (scalar)

  **Call form `liquid_vectorcf_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11030) · [LMX description: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1785) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX description: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1785)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX description: acoustic_liquid_dsp.lmx:1785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1785)

- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22441)

  Multiply each element pointwise: z[i] = x[i] * y[i]

  **Call shape [`liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22441):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mul(input__x input__y input__n input__z)
  ```

  **C implementation:** [vectorcf_mul.neon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=en#line-37)

  Source: [liquid.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11047) · [LMX adapter: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22421) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22421)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ed74104fefa79e68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22421)

- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L22732)

  Multiply each element with scalar: y[i] = x[i] * c

  **Call shape [`liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L22732):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mulscalar(input__x input__n input__c input__y)
  ```

  **C implementation:** [vectorcf_mul.neon.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=en#line-86)

  Source: [liquid.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11053) · [LMX adapter: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22712) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22712)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a3570462ca467e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_mulscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22712)

- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L22560)

  Compute l-2 norm: sqrt{ sum{ |x|^2 } }

  **Call shape [`liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L22560):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_norm(input__x input__n)
  ```

  **C implementation:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-35)

  Source: [liquid.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11078) · [LMX adapter: audio.lm2:22551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22551) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22551)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1cf4ca3c91befaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22551)

- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L22834)

  Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)

  **Call shape [`liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L22834):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_normalize(input__x input__n input__y)
  ```

  **C implementation:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-68)

  Source: [liquid.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11087) · [LMX adapter: audio.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22824) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22824)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de4128be233ea05d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX adapter: audio.lm2:22824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22824)

- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89)

  Compute l-p norm: { sum{ |x|^p } }^(1/p)

  **Call form `liquid_vectorcf_pnorm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11082) · [LMX description: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1790) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX description: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_pnorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX description: acoustic_liquid_dsp.lmx:1790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1790)

- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4)

  Compute sum of squares: sum{ |x|^2 }

  **Call form `liquid_vectorcf_sumsq`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11074) · [LMX description: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1791) · [liquid.h:11093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX description: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11093 (liquid_dsp: liquid_vectorcf_sumsq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11093) · [LMX description: acoustic_liquid_dsp.lmx:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1791)

- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L20988)

  Compute absolute value of each element: y[i] = |x[i]|

  **Call shape [`liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L20988):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_abs(input__x input__n input__y)
  ```

  **C implementation:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-111)

  Source: [liquid.h:11069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11069) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebeec61c07fb2ebf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979)

- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L20582)

  Add each element pointwise: z[i] = x[i] + y[i]

  **Call shape [`liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L20582):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_add(input__x input__y input__n input__z)
  ```

  **C implementation:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-36)

  Source: [liquid.h:11035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11035) · [LMX adapter: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20571) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48270a75d9ad3854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20571)

- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L20843)

  Add scalar to each element: y[i] = x[i] + c

  **Call shape [`liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L20843):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_addscalar(input__x input__n input__c input__y)
  ```

  **C implementation:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-63)

  Source: [liquid.h:11041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11041) · [LMX adapter: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20832) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a72f24db67ad1bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_addscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20832)

- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L20961)

  Compute angle of each element: theta[i] = arg{ x[i] }

  **Call shape [`liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L20961):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_carg(input__x input__n input__theta)
  ```

  **C implementation:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-74)

  Source: [liquid.h:11064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11064) · [LMX adapter: audio.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20952) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20952)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fcc577c7b14c1103).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_carg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20952)

- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L20948)

  Compute complex phase rotation: x[i] = exp{j theta[i]}

  **Call shape [`liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L20948):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_cexpj(input__theta input__n input__x)
  ```

  **C implementation:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-37)

  Source: [liquid.h:11059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11059) · [LMX adapter: audio.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20937) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20937)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33fafbad0159dd81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_cexpj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20937)

- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8)

  Initialize vector with scalar: x[i] = c (scalar)

  **Call form `liquid_vectorf_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11030) · [LMX description: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1797) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX description: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1797)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX description: acoustic_liquid_dsp.lmx:1797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1797)

- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20591)

  Multiply each element pointwise: z[i] = x[i] * y[i]

  **Call shape [`liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20591):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mul(input__x input__y input__n input__z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  vector multiplication (AVX)

  </details>

  **C implementation:** [vectorf_mul.avx.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=en#line-30)

  Source: [vectorf_mul.avx.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=en#line-23) · [liquid.h:11047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11047) · [LMX adapter: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3ea0357c334a08d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20571)

- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L20852)

  Multiply each element with scalar: y[i] = x[i] * c

  **Call shape [`liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L20852):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mulscalar(input__x input__n input__c input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  basic vector scalar multiplication, unrolling loop

  </details>

  **C implementation:** [vectorf_mul.avx.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=en#line-63)

  Source: [vectorf_mul.avx.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=en#line-62) · [liquid.h:11053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11053) · [LMX adapter: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20832)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dfa8bdf4f503c6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_mulscalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20832)

- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L20786)

  Compute l-2 norm: sqrt{ sum{ |x|^2 } }

  **Call shape [`liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L20786):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_norm(input__x input__n)
  ```

  **C implementation:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-35)

  Source: [liquid.h:11078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11078) · [LMX adapter: audio.lm2:20778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20778) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20778)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4678e89c9d02f646).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20778)

- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L20996)

  Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)

  **Call shape [`liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L20996):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_normalize(input__x input__n input__y)
  ```

  **C implementation:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-68)

  Source: [liquid.h:11087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11087) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e61095eec668d64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX adapter: audio.lm2:20979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20979)

- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8)

  Compute l-p norm: { sum{ |x|^p } }^(1/p)

  **Call form `liquid_vectorf_pnorm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11082) · [LMX description: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1802) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX description: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1802)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_pnorm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX description: acoustic_liquid_dsp.lmx:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1802)

- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d)

  Compute sum of squares: sum{ |x|^2 }

  **Call form `liquid_vectorf_sumsq`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11074) · [LMX description: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1803) · [liquid.h:11092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX description: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1803)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:11092 (liquid_dsp: liquid_vectorf_sumsq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-11092) · [LMX description: acoustic_liquid_dsp.lmx:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-1803)

<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Level, source position, format and prepared message argument list. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L17880)

  append a log message to the logger with variable arguments

  **Call shape [`liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L17880):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vlog(input__q input__level input__file input__line input__format input__ap)
  ```

  <a id="worked-capi_7816f04ef38903c7"></a>
  **LMX example · `liquid_vlog`**

  Compare the result of `liquid_vlog` with a reference value `expected` of the same type.

  ```lm2
  int: observed := audio\dsp\liquid_dsp\liquid_vlog(_q _level _file _line _format _ap)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  append a log message with variable arguments

  </details>

  **C implementation — source variants:** [logging.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-635) · [logging.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-780)

  Source: [logging.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-779) · [liquid.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-507) · [LMX adapter: audio.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17864)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7816f04ef38903c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:514 (liquid_dsp: liquid_vlog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-514) · [LMX adapter: audio.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-17864)

<a id="family-dsp-matrix-real"></a>
### Dense real matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L19805)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L19805):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_add(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8250) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54464142d746be0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L20289)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L20289):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8406) · [LMX adapter: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20266) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d686bf44992b7d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20266)

- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20004)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20004):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8496) · [LMX adapter: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19990) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19990)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cee4b1914f291825).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19990)

- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L19955)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L19955):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_chol(input__a input__n input__l)
  ```

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8562) · [LMX adapter: audio.lm2:19944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19944) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19944)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b25736fd29780de7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19944)

- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L20065)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L20065):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_det(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8337) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20055) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20055)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_275e59b6d458e644).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20055)

- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L19784)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L19784):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_div(input__x input__y input__z input__n)
  ```

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8326) · [LMX adapter: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19772) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19772)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c553f7b090b5b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19772)

- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L19924)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L19924):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_eye(input__x input__n)
  ```

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8430) · [LMX adapter: audio.lm2:19916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19916) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19916)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83a9d221ea2e64ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19916)

- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L20079)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L20079):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gjelim(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8452) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d49e4b65a8a5891).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20144)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20144):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gramschmidt(input__A input__r input__c input__v)
  ```

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8536) · [LMX adapter: audio.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20132) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20132)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e110ba7761635e8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20132)

- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20087)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20087):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8353) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ba7f0c2c5023831).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L20160)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L20160):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8394) · [LMX adapter: audio.lm2:20148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20148) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20148)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f09900be6d119dfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20148)

- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L20095)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L20095):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_inv(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8422) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b4e2baf0467e1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20014)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20014):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8484) · [LMX adapter: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19990) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19990)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e7b679af76fcbe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19990)

- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20250)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20250):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8508) · [LMX adapter: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20234) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20234)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40f3cf52a5e1fbd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20234)

- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20261)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20261):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8522) · [LMX adapter: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20234) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20234)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f892a67023096289).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20234)

- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L20304)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L20304):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8310) · [LMX adapter: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20266) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20266)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7da86d9a23845db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20266)

- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20192)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20192):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8383) · [LMX adapter: audio.lm2:20180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20180) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20180)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ae939da9a9bada6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20180)

- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20208)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20208):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8361) · [LMX adapter: audio.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20196) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20196)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffec1aca72e6e39e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20196)

- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L20103)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L20103):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ones(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8436) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b82b7fbbed7fe41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19817)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19817):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pdiv(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8295) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9303a2a0bd25df00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20323)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20323):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pivot(input__x input__r input__c input__i input__j)
  ```

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8460) · [LMX adapter: audio.lm2:20309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20309) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20309)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fedd017d9e428bec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20309)

- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19829)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19829):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pmul(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8280) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_372cdcc67fb59b91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L20111)

  Print array as matrix to stdout

  **Call shape [`matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L20111):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_print(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8242) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_456525146de2a45a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20229)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20229):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8546) · [LMX adapter: audio.lm2:20213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20213) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20213)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f66d44f000861fa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20213)

- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L19841)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L19841):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_sub(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8265) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee78711518f7084a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:19789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19789)

- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20341)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20341):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  <a id="worked-capi_893e6947463f6256"></a>
  **LMX example · `matrix_swaprows`**

  Each row of a two-row matrix holds three readings. Swap the rows in the original buffer.

  ```lm2
  uint: rows := 2
  uint: columns := 3
  int: status := audio\dsp\liquid_dsp\matrix_swaprows(readings rows columns 0 1)
  ```

  On success the status is zero. The first three elements of `readings` now hold the former second row and the next three hold the first.

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8472) · [LMX adapter: audio.lm2:20327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20327) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20327)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_893e6947463f6256).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20327)

- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L20119)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L20119):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_trans(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8345) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a467724517213f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20176)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20176):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8372) · [LMX adapter: audio.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20164) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be8756c1f5f64743).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20164)

- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20127)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L20127):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_zeros(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8444) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069) · [liquid.h:8578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1fcf848f8f1174d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8578 (liquid_dsp: matrix_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8578) · [LMX adapter: audio.lm2:20069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20069)

- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L21575)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L21575):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_add(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8250) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8270dab30131d625).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L22022)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L22022):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8406) · [LMX adapter: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21999) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae79ab88286b53f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21999)

- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21805)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21805):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8496) · [LMX adapter: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21791) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1facc4a600332ddb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21791)

- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L21742)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L21742):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_chol(input__a input__n input__l)
  ```

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8562) · [LMX adapter: audio.lm2:21731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21731) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21731)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af6e525a65c118dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21731)

- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L21913)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L21913):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_det(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8337) · [LMX adapter: audio.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21903) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21903)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dab45e2cb5c36bc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21903)

- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L21628)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L21628):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_div(input__x input__y input__z input__n)
  ```

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8326) · [LMX adapter: audio.lm2:21616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21616) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21616)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4087956fb5a971f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21616)

- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L21711)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L21711):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_eye(input__x input__n)
  ```

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8430) · [LMX adapter: audio.lm2:21703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21703) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cd63aa22e6d1d68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21703)

- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21851)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21851):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gjelim(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8452) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_474603aeeb9be99e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21930)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21930):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gramschmidt(input__A input__r input__c input__v)
  ```

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8536) · [LMX adapter: audio.lm2:21918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21918) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21918)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_424e5a062f7b1320).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21918)

- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21859)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21859):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8353) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83f1b9dc71e6c2b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21946)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21946):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8394) · [LMX adapter: audio.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21934) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21934)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93bb39d6ceba58a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21934)

- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L21867)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L21867):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_inv(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8422) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55953d0dadbe7c13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21815)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21815):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8484) · [LMX adapter: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21791) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21791)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1351b8ce2e39422).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21791)

- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L22079)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L22079):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8508) · [LMX adapter: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22063) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22063)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b4ce95a194257b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22063)

- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L22090)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L22090):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8522) · [LMX adapter: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22063) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22063)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f31c1a8b1dc3284c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22063)

- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L22037)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L22037):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8310) · [LMX adapter: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21999) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21999)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67d2368662684c08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21999)

- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21978)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21978):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8383) · [LMX adapter: audio.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21966) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21966)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0787d116d6e2627).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21966)

- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21994)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21994):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8361) · [LMX adapter: audio.lm2:21982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21982) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21982)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1414a4be3666664).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21982)

- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L21875)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L21875):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ones(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8436) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c44fc2c07111a00f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L21587)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L21587):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pdiv(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8295) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae9144f525a37f44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L22109)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L22109):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pivot(input__x input__r input__c input__i input__j)
  ```

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8460) · [LMX adapter: audio.lm2:22095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22095) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22095)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3271e53fa21c7d70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22095)

- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L21599)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L21599):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pmul(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8280) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_714ba7c1d778672a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L21883)

  Print array as matrix to stdout

  **Call shape [`matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L21883):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_print(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8242) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74030588e78fb5a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22058)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22058):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8546) · [LMX adapter: audio.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22042) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22042)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f85826402a8461a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22042)

- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L21611)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L21611):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_sub(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8265) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_225ac6c4f8f00655).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21559)

- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L22127)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L22127):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8472) · [LMX adapter: audio.lm2:22113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22113) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22113)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c5c6ccaecb10701).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:22113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22113)

- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L21891)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L21891):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_trans(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8345) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c698c194561361db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21962)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21962):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8372) · [LMX adapter: audio.lm2:21950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21950) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21950)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57d6965e56c78b3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21950)

- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21899)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21899):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_zeros(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8444) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841) · [liquid.h:8581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe3ed2062a8e7ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8581 (liquid_dsp: matrixc_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8581) · [LMX adapter: audio.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21841)

- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L20409)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L20409):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_add(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8250) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ac2d74b0dcc123b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21483)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21483):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8406) · [LMX adapter: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21460) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_faebb9dba3ac5ba4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21460)

- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21031)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21031):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8496) · [LMX adapter: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21017) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21017)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2cb4660495fa62c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21017)

- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L20917)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L20917):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_chol(input__a input__n input__l)
  ```

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8562) · [LMX adapter: audio.lm2:20906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20906) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20906)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_161f9ed06a5a5dc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20906)

- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L21224)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L21224):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_det(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8337) · [LMX adapter: audio.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21214) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21214)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a19c979deb90f7fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21214)

- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L20388)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L20388):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_div(input__x input__y input__z input__n)
  ```

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8326) · [LMX adapter: audio.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20376) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20376)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37a11dd1133c2953).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20376)

- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L20798)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L20798):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_eye(input__x input__n)
  ```

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8430) · [LMX adapter: audio.lm2:20790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20790) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20790)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8bee327f37a5bc6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20790)

- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21238)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21238):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gjelim(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8452) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_010b11ef36d54aa6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21303)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21303):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gramschmidt(input__A input__r input__c input__v)
  ```

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8536) · [LMX adapter: audio.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21291) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21291)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb1ae5451a6c93ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21291)

- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21246)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21246):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8353) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_112a18910136784b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21319)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21319):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8394) · [LMX adapter: audio.lm2:21307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21307) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21307)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b884ae9613635a05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21307)

- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21254)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21254):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_inv(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8422) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ade29b8d2f82910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21041)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21041):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8484) · [LMX adapter: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21017) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21017)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c104110be70d6fe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21017)

- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21444)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21444):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8508) · [LMX adapter: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21428) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_603a45281c305d22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21428)

- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21455)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21455):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8522) · [LMX adapter: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21428) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21428)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64a8c78ebfcd1e99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21428)

- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21498):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8310) · [LMX adapter: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21460) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21460)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21460)

- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21351)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21351):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8383) · [LMX adapter: audio.lm2:21339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21339) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21339)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_617222a9ff42f4af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21339)

- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21367)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21367):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8361) · [LMX adapter: audio.lm2:21355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21355) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21355)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b1728a238459221).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21355)

- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21262)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21262):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ones(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8436) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f45ab0a56e206cc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20421)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20421):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pdiv(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8295) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4da8c59793c4bc37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21517)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21517):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pivot(input__x input__r input__c input__i input__j)
  ```

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8460) · [LMX adapter: audio.lm2:21503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21503) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21503)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b4dbf5084ae2dbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21503)

- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20433)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20433):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pmul(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8280) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04ad95e0ce082cd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L21270)

  Print array as matrix to stdout

  **Call shape [`matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L21270):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_print(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8242) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fb5f6b05255f0fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21388)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21388):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8546) · [LMX adapter: audio.lm2:21372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21372) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21372)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b4789db6bcda72a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21372)

- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20445)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20445):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_sub(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8265) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d78966d4c41bec8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:20393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20393)

- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21535)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21535):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8472) · [LMX adapter: audio.lm2:21521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21521) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21521)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03a24f038e1182a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21521)

- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21278)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21278):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_trans(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8345) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81b40cd27a01b698).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21335)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21335):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8372) · [LMX adapter: audio.lm2:21323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21323) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21323)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7680d6edef7e79f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21323)

- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21286)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21286):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_zeros(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8444) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228) · [liquid.h:8577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f39e0c555a55828).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8577 (liquid_dsp: matrixf_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8577) · [LMX adapter: audio.lm2:21228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21228)

<a id="family-dsp-matrix-complex"></a>
### Dense complex matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22179)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22179):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_add(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8250) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1199e78b589a246d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L23207)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L23207):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8406) · [LMX adapter: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23184) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23184)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_344705fa8146be57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_aug)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23184)

- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L22853)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L22853):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8496) · [LMX adapter: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22839) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48f337d506b2d836).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_cgsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22839)

- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L22776)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L22776):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_chol(input__a input__n input__l)
  ```

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8562) · [LMX adapter: audio.lm2:22765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22765) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22765)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d98902c7b94b546).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_chol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22765)

- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L23045)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L23045):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_det(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8337) · [LMX adapter: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23035) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23035)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48612305da25cd1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23035)

- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L22232)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L22232):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_div(input__x input__y input__z input__n)
  ```

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8326) · [LMX adapter: audio.lm2:22220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22220) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22220)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5f6a6a0e5ec27ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22220)

- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L22579)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L22579):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_eye(input__x input__n)
  ```

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8430) · [LMX adapter: audio.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22564) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22564)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd014f0618f5aa3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22564)

- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L22983)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L22983):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gjelim(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8452) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be75e8908ae65210).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_gjelim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23062)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23062):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gramschmidt(input__A input__r input__c input__v)
  ```

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8536) · [LMX adapter: audio.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23050) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23050)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8b24dfdda1a86bc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23050)

- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22991)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22991):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8353) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8dd7fe3c46e2d91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L23078)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L23078):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8394) · [LMX adapter: audio.lm2:23066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23066) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23066)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c570e7fe646f459).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_hermitian_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23066)

- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L22999)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L22999):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_inv(input__x input__r input__c)
  ```

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8422) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99134ada36a24ae0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L22863)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L22863):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8484) · [LMX adapter: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22839) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22839)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37f0b004b0488dc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_linsolve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22839)

- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L23168)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L23168):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8508) · [LMX adapter: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23152) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f110efaed94e8a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_ludecomp_crout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23152)

- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L23179)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L23179):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8522) · [LMX adapter: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23152) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23152)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f62811ee96a05f14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_ludecomp_doolittle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23152)

- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L23222)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L23222):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8310) · [LMX adapter: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23184) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23184)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edcdcde08c9ff7da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23184)

- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L23110)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L23110):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8383) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23098) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23098)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c95c0465f3731922).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_mul_hermitian)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23098)

- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L23126)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L23126):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8361) · [LMX adapter: audio.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23114) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23114)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63aec61ead08fb3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_mul_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23114)

- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L23007)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L23007):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ones(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8436) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec45c1b49c5ce163).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_ones)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L22191)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L22191):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pdiv(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8295) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_631b3cdbae9dbe3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_pdiv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L23241)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L23241):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pivot(input__x input__r input__c input__i input__j)
  ```

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8460) · [LMX adapter: audio.lm2:23227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23227) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23227)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a53148b2c6fbf85d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_pivot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23227)

- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L22203)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L22203):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pmul(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8280) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8161fb55ae580d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_pmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L23015)

  Print array as matrix to stdout

  **Call shape [`matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L23015):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_print(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8242) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6095a1968d7cf7f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23147)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L23147):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8546) · [LMX adapter: audio.lm2:23131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23131) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23131)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d3c14d7615305f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_qrdecomp_gramschmidt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23131)

- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L22215)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L22215):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_sub(input__x input__y input__z input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8265) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82481dbcbbf53fed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22163)

- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L23259)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L23259):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  <a id="worked-capi_285a09891566887a"></a>
  **LMX example · `matrixcf_swaprows`**

  Swap the first and last rows of a three-by-two complex matrix.

  ```lm2
  uint: rows := 3
  uint: columns := 2
  int: status := audio\dsp\liquid_dsp\matrixcf_swaprows(samples rows columns 0 2)
  ```

  Row numbers start at zero. Swapping rows 0 and 2 leaves the middle row intact. Zero in `status` means success.

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8472) · [LMX adapter: audio.lm2:23245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23245) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23245)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_285a09891566887a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_swaprows)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23245)

- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L23023)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L23023):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_trans(input__x input__r input__c)
  ```

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8345) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7fb3578f2bf1f43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_trans)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L23094)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L23094):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8372) · [LMX adapter: audio.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23082) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23082)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72fb0d8a790e98cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_transpose_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:23082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23082)

- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L23031)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L23031):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_zeros(input__x input__r input__c)
  ```

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8444) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973) · [liquid.h:8580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50fd403890c9778d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8580 (liquid_dsp: matrixcf_zeros)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8580) · [LMX adapter: audio.lm2:22973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22973)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_p`, `_poly`, `_k` | Coefficients in ascending powers; `_k` is their count and degree is `_k−1`. Fitting writes the result here. |
| `_x`, `_y`, `_n`, `_x0` | For fit/interpolation, `_n` points and values; `_x0` is the evaluation point. For `val`, `_x` is one argument value. |
| `_w`, `_roots` | Barycentric weights or output array of `_k−1` roots. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Polynomial factors with specified orders and the result coefficient array. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20050)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20050):**

  ```lm2
  audio\dsp\liquid_dsp\poly_findroots(input__poly input__n input__roots)
  ```

  **C implementation:** [poly.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.c&lang=en#line-51)

  Source: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8114) · [LMX adapter: audio.lm2:20040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20040) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:20040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20040)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f576b3ea87632e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:20040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20040)

- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `poly_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8131) · [LMX description: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2173) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX description: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2173)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX description: acoustic_liquid_dsp.lmx:2173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2173)

- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L19911)

  Perform least-squares polynomial fit on data set

  **Call shape [`poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L19911):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit(input__x input__y input__n input__p input__k)
  ```

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8011) · [LMX adapter: audio.lm2:19897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19897) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19897)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd5b1d45060f4a21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19897)

- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19892)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19892):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange(input__x input__y input__n input__p)
  ```

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8023) · [LMX adapter: audio.lm2:19880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19880) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19880)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_036f868b93a35203).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19880)

- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19985)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19985):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8044) · [LMX adapter: audio.lm2:19975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19975) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19975)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1650ad6935fb1bf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19975)

- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L20035)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L20035):**

  ```lm2
  audio\dsp\liquid_dsp\poly_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8139) · [LMX adapter: audio.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20019) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20019)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac1fed1f493bb0fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20019)

- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L19939)

  Evaluate polynomial _p at value _x

  **Call shape [`poly_val`](../../docs/core_catalog/bindings/audio.lm2#L19939):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val(input__p input__k input__x)
  ```

  <a id="worked-capi_43017aeaa47925be"></a>
  **LMX example · `poly_val`**

  Measure how far the result of `poly_val` lies from `reference`.

  ```lm2
  double: observed := audio\dsp\liquid_dsp\poly_val(_p _k _x)
  double: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8003) · [LMX adapter: audio.lm2:19929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19929) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19929)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_43017aeaa47925be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19929)

- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19767)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19767):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8052) · [LMX adapter: audio.lm2:19753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19753) · [liquid.h:8156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19753)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff0ae96918722192).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8156 (liquid_dsp: poly_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8156) · [LMX adapter: audio.lm2:19753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-19753)

- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21756)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21756):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_findroots(input__poly input__n input__roots)
  ```

  **C implementation:** [polyc.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyc.c&lang=en#line-51)

  Source: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8114) · [LMX adapter: audio.lm2:21746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21746) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21746)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f239ea60204cfff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21746)

- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `polyc_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8131) · [LMX description: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2187) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX description: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2187)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX description: acoustic_liquid_dsp.lmx:2187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2187)

- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L21664)

  Perform least-squares polynomial fit on data set

  **Call shape [`polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L21664):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit(input__x input__y input__n input__p input__k)
  ```

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8011) · [LMX adapter: audio.lm2:21650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21650) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21650)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d885bda9c32de807).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21650)

- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21698)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21698):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange(input__x input__y input__n input__p)
  ```

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8023) · [LMX adapter: audio.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21686) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21686)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37030a40ee66ec68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21686)

- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21786)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21786):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8044) · [LMX adapter: audio.lm2:21776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21776) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21776)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ae61c8b1fd9b617).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21776)

- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21836)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21836):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8139) · [LMX adapter: audio.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21820) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21820)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59e6d02b775be6b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21820)

- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L21726)

  Evaluate polynomial _p at value _x

  **Call shape [`polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L21726):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val(input__p input__k input__x)
  ```

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8003) · [LMX adapter: audio.lm2:21716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21716) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21716)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10cd2ea244a3f13d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21716)

- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21554)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21554):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8052) · [LMX adapter: audio.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21540) · [liquid.h:8164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21540)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3b9eee1387ed3a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8164 (liquid_dsp: polyc_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8164) · [LMX adapter: audio.lm2:21540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21540)

- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L22790)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L22790):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_findroots(input__poly input__n input__roots)
  ```

  **C implementation:** [polycf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolycf.c&lang=en#line-51)

  Source: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8114) · [LMX adapter: audio.lm2:22780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22780) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22780)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ccf30ed172ca587).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22780)

- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `polycf_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8131) · [LMX description: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2201) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX description: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2201)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX description: acoustic_liquid_dsp.lmx:2201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2201)

- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L22355)

  Perform least-squares polynomial fit on data set

  **Call shape [`polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L22355):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit(input__x input__y input__n input__p input__k)
  ```

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8011) · [LMX adapter: audio.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22341) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22341)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d9223843401eeb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22341)

- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22417)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22417):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange(input__x input__y input__n input__p)
  ```

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8023) · [LMX adapter: audio.lm2:22405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22405) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22405)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f1c4cf1e7a0cc04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22405)

- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22820)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22820):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8044) · [LMX adapter: audio.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22810) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22810)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9444b83676434cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22810)

- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22954)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22954):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8139) · [LMX adapter: audio.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22938) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22938)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cabf675dd9b10c5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22938)

- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L22707)

  Evaluate polynomial _p at value _x

  **Call shape [`polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L22707):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val(input__p input__k input__x)
  ```

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8003) · [LMX adapter: audio.lm2:22697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22697) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22697)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7d2644cf478e213).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22697)

- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22158)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22158):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8052) · [LMX adapter: audio.lm2:22144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22144) · [liquid.h:8168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22144)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1837eb1b7c4a8a16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8168 (liquid_dsp: polycf_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8168) · [LMX adapter: audio.lm2:22144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-22144)

- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21154)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21154):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_findroots(input__poly input__n input__roots)
  ```

  **C implementation:** [polyf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyf.c&lang=en#line-51)

  Source: [liquid.h:8114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8114) · [LMX adapter: audio.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21144) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21144)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d4e935a3d8c9142).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_findroots)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:21144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21144)

- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `polyf_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8131) · [LMX description: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2215) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX description: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2215)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_findroots_bairstow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX description: acoustic_liquid_dsp.lmx:2215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Facoustic_liquid_dsp.lmx&lang=en#line-2215)

- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20610)

  Perform least-squares polynomial fit on data set

  **Call shape [`polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20610):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit(input__x input__y input__n input__p input__k)
  ```

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8011) · [LMX adapter: audio.lm2:20596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20596) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20596)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8e11cb4effe24f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_fit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20596)

- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20567)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20567):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange(input__x input__y input__n input__p)
  ```

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8023) · [LMX adapter: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20555) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20555)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_923019241c376bac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_fit_lagrange)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20555)

- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20975)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20975):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8044) · [LMX adapter: audio.lm2:20965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20965) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20965)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd502b9c925a006c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_fit_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20965)

- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21139)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21139):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8139) · [LMX adapter: audio.lm2:21123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21123) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:21123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21123)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d4d77a5214ed0fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:21123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21123)

- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L20827)

  Evaluate polynomial _p at value _x

  **Call shape [`polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L20827):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val(input__p input__k input__x)
  ```

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8003) · [LMX adapter: audio.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20817) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20817)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9dcec2ee6af086c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_val)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20817)

- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20371)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20371):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8052) · [LMX adapter: audio.lm2:20357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20357) · [liquid.h:8160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20357)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff5ec97ec5ee673a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8160 (liquid_dsp: polyf_val_lagrange_barycentric)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8160) · [LMX adapter: audio.lm2:20357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-20357)

<a id="family-dsp-smatrix"></a>
### Sparse matrices

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Row/column counts; in element access, `_m`, `_n` specify row and column indices. |
| `_v` | Value to store in a sparse-matrix element. |
| `_x`, `_y`, `_z`, `_A` | Selected operation’s matrices/vectors: `_z` is the binary matrix-operation result, `_y` the matrix–vector product output. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L31343)

  Zero all elements and retain allocated memory

  **Call shape [`smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L31343):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_clear(input__q)
  ```

  **C implementation:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-257)

  Source: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8628) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7c5a778653cc24c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L33066)

  Create \(M \times N\) sparse matrix, initialized with zeros

  **Call shape [`smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L33066):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create(input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-70)

  Source: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8597) · [LMX adapter: audio.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33058) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33058)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0182e72f5048510c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:33058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33058)

- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23505)

  Create \(M \times N\) sparse matrix, initialized on array

  **Call shape [`smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23505):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create_array(input__x input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-115)

  Source: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8603) · [LMX adapter: audio.lm2:23495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23495) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:23495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23495)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3c588ae3cb6d786).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:23495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23495)

- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L24638)

  Delete an element at index, freeing memory

  **Call shape [`smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L24638):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_delete(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-364)

  Source: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8652) · [LMX adapter: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24628) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24628)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7daf54773f282a7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24628)

- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31349)

  Destroy object, freeing all internal memory

  **Call shape [`smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31349):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_destroy(input__q)
  ```

  **C implementation:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-137)

  Source: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8611) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab26e166cb604331).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L31356)

  Initialize to identity matrix; set all diagonal elements to 1, all others to 0. This is done with both square and non-square matrices.

  **Call shape [`smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L31356):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_eye(input__q)
  ```

  **C implementation:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-463)

  Source: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8679) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b12f6bc836f4773).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L24660)

  Get the value from matrix at specified row and column

  **Call shape [`smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L24660):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_get(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-444)

  Source: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8671) · [LMX adapter: audio.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24650) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24650)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82124228f6ad1c45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24650)

- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L24677)

  Insert an element at index, allocating memory as necessary

  **Call shape [`smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L24677):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_insert(input__q input__m input__n input__v)
  ```

  **C implementation:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-311)

  Source: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8642) · [LMX adapter: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24665) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24665)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_510fd53c524602a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24665)

- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L24646)

  Determine if value has been set (allocated memory)

  **Call shape [`smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L24646):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_isset(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-292)

  Source: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8634) · [LMX adapter: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24628) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24628)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ba5a95e1b2e6b514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_isset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24628)

- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L31388)

  Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Call shape [`smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L31388):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mul(input__x input__y input__z)
  ```

  **C implementation:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-477)

  Source: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8683) · [LMX adapter: audio.lm2:31378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31378) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31378)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e319bc16af95a957).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31378)

- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L24593)

  smatrix cross methods

  **Call shape [`smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L24593):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mulf(input__A input__x input__mx input__nx input__y input__my input__ny)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply sparse binary matrix by floating-point matrix
  _q  :   sparse matrix, [size: A->M x A->N]

  smatrix cross methods

  multiply sparse binary matrix by floating-point matrix
  _q  :   sparse matrix [size: A->M x A->N]

  </details>

  **C implementation:** [smatrixb.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=en#line-59)

  Source: [smatrixb.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=en#line-51) · [liquid.h:8703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8703) · [LMX adapter: audio.lm2:24575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24575)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e83531e0e63cdff3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8711 (liquid_dsp: smatrixb_mulf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8711) · [LMX adapter: audio.lm2:24575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24575)

- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L31362)

  Print sparse matrix in compact form to stdout

  **Call shape [`smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L31362):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print(input__q)
  ```

  **C implementation:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-164)

  Source: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8614) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb6bcc2ab788476a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L31374)

  Zero all elements and clear memory

  **Call shape [`smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L31374):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_reset(input__q)
  ```

  **C implementation:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-279)

  Source: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8631) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e426dfb98f9d626d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:31337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31337)

- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L24686)

  Set the value in matrix at specified row and column, allocating memory if needed

  **Call shape [`smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L24686):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_set(input__q input__m input__n input__v)
  ```

  **C implementation:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-414)

  Source: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8660) · [LMX adapter: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24665) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24665)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80f1fb90bff5e4e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24665)

- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L24623)

  Get size of sparse matrix (number of rows and columns)

  **Call shape [`smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L24623):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_size(input__q input__m input__n)
  ```

  <a id="worked-capi_a2a8b7d1bfef5641"></a>
  **LMX example · `smatrixb_size`**

  Check whether a sparse matrix is square. Pass two addresses for the row and column counts.

  ```lm2
  uint: rows := 0
  uint: columns := 0
  int: status := audio\dsp\liquid_dsp\smatrixb_size(matrix @rows @columns)
  int: square := status = 0 && rows = columns
  ```

  The dimensions are written to `rows` and `columns`. If the call succeeds and the two counts agree, `square` equals 1.

  **C implementation:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-247)

  Source: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8620) · [LMX adapter: audio.lm2:24613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24613) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24613)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2a8b7d1bfef5641).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24613)

- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24608)

  Multiply sparse matrix by vector

  **Call shape [`smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24608):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmul(input__q input__x input__y)
  ```

  **C implementation:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-551)

  Source: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8691) · [LMX adapter: audio.lm2:24598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24598) · [liquid.h:8699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24598)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ca61a76027ce187a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8699 (liquid_dsp: smatrixb_vmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8699) · [LMX adapter: audio.lm2:24598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24598)

- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L24570)

  multiply sparse binary matrix by floating-point vector

  **Call shape [`smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L24570):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmulf(input__q input__x input__y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply sparse binary matrix by floating-point vector

  </details>

  **C implementation:** [smatrixb.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=en#line-96)

  Source: [smatrixb.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=en#line-92) · [liquid.h:8719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8719) · [LMX adapter: audio.lm2:24560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24560)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_753999ae9ac5ecaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8723 (liquid_dsp: smatrixb_vmulf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8723) · [LMX adapter: audio.lm2:24560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24560)

- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31409)

  Zero all elements and retain allocated memory

  **Call shape [`smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31409):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_clear(input__q)
  ```

  **C implementation:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-257)

  Source: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8628) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcb1cc4f78a4782c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L33078)

  Create \(M \times N\) sparse matrix, initialized with zeros

  **Call shape [`smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L33078):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create(input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-70)

  Source: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8597) · [LMX adapter: audio.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33070) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33070)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0761970ee4e2413).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:33070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33070)

- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21210)

  Create \(M \times N\) sparse matrix, initialized on array

  **Call shape [`smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21210):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create_array(input__x input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-115)

  Source: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8603) · [LMX adapter: audio.lm2:21200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21200) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:21200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21200)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e16a7d29b2a01ee4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:21200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-21200)

- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L24745)

  Delete an element at index, freeing memory

  **Call shape [`smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L24745):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_delete(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-364)

  Source: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8652) · [LMX adapter: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24735) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24735)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c5ecd1e6d156e0b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24735)

- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31415)

  Destroy object, freeing all internal memory

  **Call shape [`smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31415):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_destroy(input__q)
  ```

  **C implementation:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-137)

  Source: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8611) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86ad3355cc3c36e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L31422)

  Initialize to identity matrix; set all diagonal elements to 1, all others to 0. This is done with both square and non-square matrices.

  **Call shape [`smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L31422):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_eye(input__q)
  ```

  **C implementation:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-463)

  Source: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8679) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_644190645869b92f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L24731)

  Get the value from matrix at specified row and column

  **Call shape [`smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L24731):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_get(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-444)

  Source: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8671) · [LMX adapter: audio.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24721) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24721)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4ef8b11d5030aca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24721)

- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L24770)

  Insert an element at index, allocating memory as necessary

  **Call shape [`smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L24770):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_insert(input__q input__m input__n input__v)
  ```

  **C implementation:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-311)

  Source: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8642) · [LMX adapter: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24758) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cff0817c1690102e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24758)

- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L24753)

  Determine if value has been set (allocated memory)

  **Call shape [`smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L24753):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_isset(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-292)

  Source: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8634) · [LMX adapter: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24735) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24735)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da91c52dcc479ff2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_isset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24735)

- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L31454)

  Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Call shape [`smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L31454):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_mul(input__x input__y input__z)
  ```

  **C implementation:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-477)

  Source: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8683) · [LMX adapter: audio.lm2:31444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31444) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31444)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5beb434ac33243f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31444)

- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L31428)

  Print sparse matrix in compact form to stdout

  **Call shape [`smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L31428):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print(input__q)
  ```

  **C implementation:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-164)

  Source: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8614) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6eb3f640b5efda54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31440)

  Zero all elements and clear memory

  **Call shape [`smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31440):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_reset(input__q)
  ```

  **C implementation:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-279)

  Source: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8631) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb0a4772bd381253).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31403)

- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L24779)

  Set the value in matrix at specified row and column, allocating memory if needed

  **Call shape [`smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L24779):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_set(input__q input__m input__n input__v)
  ```

  **C implementation:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-414)

  Source: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8660) · [LMX adapter: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24758) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24758)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3251d28d68f9f2a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24758)

- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L24716)

  Get size of sparse matrix (number of rows and columns)

  **Call shape [`smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L24716):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_size(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-247)

  Source: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8620) · [LMX adapter: audio.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24706) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24706)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59834059c01a684d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24706)

- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24701)

  Multiply sparse matrix by vector

  **Call shape [`smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24701):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_vmul(input__q input__x input__y)
  ```

  **C implementation:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-551)

  Source: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8691) · [LMX adapter: audio.lm2:24691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24691) · [liquid.h:8700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24691)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5f89fc45fc3e7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8700 (liquid_dsp: smatrixf_vmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8700) · [LMX adapter: audio.lm2:24691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24691)

- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L31475)

  Zero all elements and retain allocated memory

  **Call shape [`smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L31475):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_clear(input__q)
  ```

  **C implementation:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-257)

  Source: [liquid.h:8628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8628) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e69ba1d94ab516d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L33090)

  Create \(M \times N\) sparse matrix, initialized with zeros

  **Call shape [`smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L33090):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create(input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-70)

  Source: [liquid.h:8597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8597) · [LMX adapter: audio.lm2:33082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33082) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:33082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33082)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd0cd7c49521cf0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:33082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-33082)

- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23274)

  Create \(M \times N\) sparse matrix, initialized on array

  **Call shape [`smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23274):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create_array(input__x input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-115)

  Source: [liquid.h:8603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8603) · [LMX adapter: audio.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23264) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23264)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ca74b94f7684e58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_create_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:23264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-23264)

- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L24824)

  Delete an element at index, freeing memory

  **Call shape [`smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L24824):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_delete(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-364)

  Source: [liquid.h:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8652) · [LMX adapter: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24814) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b3d96e2feae023c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24814)

- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31481)

  Destroy object, freeing all internal memory

  **Call shape [`smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31481):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_destroy(input__q)
  ```

  **C implementation:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-137)

  Source: [liquid.h:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8611) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d67baeb7ff6b684).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L31488)

  Initialize to identity matrix; set all diagonal elements to 1, all others to 0. This is done with both square and non-square matrices.

  **Call shape [`smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L31488):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_eye(input__q)
  ```

  **C implementation:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-463)

  Source: [liquid.h:8679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8679) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4082ed9d59270220).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_eye)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L24846)

  Get the value from matrix at specified row and column

  **Call shape [`smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L24846):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_get(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-444)

  Source: [liquid.h:8671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8671) · [LMX adapter: audio.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24836) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24836)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99ceefbb75ec262c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24836)

- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L24863)

  Insert an element at index, allocating memory as necessary

  **Call shape [`smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L24863):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_insert(input__q input__m input__n input__v)
  ```

  **C implementation:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-311)

  Source: [liquid.h:8642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8642) · [LMX adapter: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24851) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f725042406ed90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_insert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24851)

- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L24832)

  Determine if value has been set (allocated memory)

  **Call shape [`smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L24832):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_isset(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-292)

  Source: [liquid.h:8634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8634) · [LMX adapter: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24814) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24814)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12334db9bca0662f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_isset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24814)

- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L31520)

  Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Call shape [`smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L31520):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_mul(input__x input__y input__z)
  ```

  **C implementation:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-477)

  Source: [liquid.h:8683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8683) · [LMX adapter: audio.lm2:31510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31510) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31510)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e742b0a9a313458).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31510)

- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L31494)

  Print sparse matrix in compact form to stdout

  **Call shape [`smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L31494):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print(input__q)
  ```

  **C implementation:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-164)

  Source: [liquid.h:8614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8614) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad96efa4344e1347).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L31506)

  Zero all elements and clear memory

  **Call shape [`smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L31506):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_reset(input__q)
  ```

  **C implementation:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-279)

  Source: [liquid.h:8631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8631) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d152273abea0dc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:31469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-31469)

- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L24872)

  Set the value in matrix at specified row and column, allocating memory if needed

  **Call shape [`smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L24872):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_set(input__q input__m input__n input__v)
  ```

  **C implementation:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-414)

  Source: [liquid.h:8660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8660) · [LMX adapter: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24851) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54814f358358cd53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24851)

- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L24809)

  Get size of sparse matrix (number of rows and columns)

  **Call shape [`smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L24809):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_size(input__q input__m input__n)
  ```

  **C implementation:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-247)

  Source: [liquid.h:8620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8620) · [LMX adapter: audio.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24799) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24799)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9a939ce779f6445).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24799)

- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24794)

  Multiply sparse matrix by vector

  **Call shape [`smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24794):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_vmul(input__q input__x input__y)
  ```

  **C implementation:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-551)

  Source: [liquid.h:8691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8691) · [LMX adapter: audio.lm2:24784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24784) · [liquid.h:8701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24784)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_536fbb851b9804ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [C source: liquid.h:8701 (liquid_dsp: smatrixi_vmul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Finclude%2Fliquid.h&lang=en#line-8701) · [LMX adapter: audio.lm2:24784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-24784)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
