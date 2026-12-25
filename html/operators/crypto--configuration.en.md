# Configuration and diagnostics

Configuration and diagnostics — the Apache APR-util, libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Initialize the cryptographic library and its randomness sources, then query versions, capabilities and error messages. Capability checks help select an available algorithm variant.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L6) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-configuration"></a>
## Configuration and diagnostics

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`f` is the APR crypto context to clean up; `driver` is the crypto driver to shut down.

- [`crypto.crypto_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L444)

  Clean encryption / decryption context.

  **Result:** Returns APR_ENOTIMPL if not supported.

  **Call shape [`apr_crypto_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L444):**

  ```lm2
  crypto.apr_util\crypto_cleanup(input_f)
  ```

  <a id="worked-capi_d6bb21ee3e862880"></a>
  **LMX example · `apr_crypto_cleanup`**

  Call `crypto_cleanup` once and compare the status with the one expected for this case.

  ```lm2
  observed :crypto.apr_util\apr_status_t crypto.apr_util\crypto_cleanup(f)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  note: After cleanup, a context is free to be reused if necessary.

  </details>

  **C implementation:** [apr_crypto.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-646)

  Source: [apr_crypto.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-483) · [LMX adapter: crypto.lm2:437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-437) · [apr_crypto.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-489) · [LMX adapter: crypto.lm2:437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-437)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d6bb21ee3e862880).

  <a id="reading-method-capi_d6bb21ee3e862880"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.crypto_shutdown`](../../docs/core_catalog/bindings/crypto.lm2#L468)

  Shutdown the crypto library.

  **Result:** Returns APR_ENOTIMPL if not supported.

  **Call shape [`apr_crypto_shutdown`](../../docs/core_catalog/bindings/crypto.lm2#L468):**

  ```lm2
  crypto.apr_util\crypto_shutdown(input_driver)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: After shutdown, it is expected that the init function can be called again.

  </details>

  **C implementation:** [apr_crypto.c:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-657)

  Source: [apr_crypto.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-491) · [LMX adapter: crypto.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-461) · [apr_crypto.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-497) · [LMX adapter: crypto.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-461)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c43a0e80529fa71f).

  <a id="reading-method-capi_c43a0e80529fa71f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Meaning and use |
| --- | --- |
| `f`, `driver`, `params`, `pool`, `result` | Crypto driver, its parameters and APR pool. `make` creates `f`; `error` reads an existing `f` and returns error details through `result`. |
| `buffer`, `size`, `buflen`, `errnum`, `error_code`, `high`, `low`, `file`, `line` | `crypto_clear` registers wiping of `size` bytes in `buffer` when the pool is cleaned up; `strerror` writes the `errnum` description into capacity `buflen`. `high/low` are error-code parts, and `file/line` identify the error location. |
| `buf`, `buf_len` | Seed buffer and byte length: read fills the buffer; write reads it. |
| `tt`, `tm_buf` | Epoch time in seconds and output UTC calendar fields. |
| `s`, `n`, `fmt`, `arg`, `varargs` | Output string, byte capacity, format and substituted values. |
| `location`, `methods`, `ctx` | Secure-key location and driver method table; `ctx` is platform state to tear down. |

- [`crypto.crypto_clear`](../../docs/core_catalog/bindings/crypto.lm2#L169)

  Zero out the buffer provided when the pool is cleaned up.

  **Call shape [`apr_crypto_clear`](../../docs/core_catalog/bindings/crypto.lm2#L169):**

  ```lm2
  crypto.apr_util\crypto_clear(input_pool input_buffer input_size)
  ```

  **C implementation:** [apr_crypto.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-131)

  Source: [apr_crypto.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-180) · [LMX adapter: crypto.lm2:159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-159) · [apr_crypto.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-187) · [LMX adapter: crypto.lm2:159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_db9a131f5676ec67).

  <a id="reading-method-capi_db9a131f5676ec67"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.crypto_error`](../../docs/core_catalog/bindings/crypto.lm2#L360)

  Get the result of the last operation on a context. If the result is NULL, the operation was successful.

  **Result:** APR_SUCCESS for success

  **Call shape [`apr_crypto_error`](../../docs/core_catalog/bindings/crypto.lm2#L360):**

  ```lm2
  crypto.apr_util\crypto_error(input_result input_f)
  ```

  **C implementation:** [apr_crypto.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-366)

  Source: [apr_crypto.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-243) · [LMX adapter: crypto.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-351) · [apr_crypto.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-250) · [LMX adapter: crypto.lm2:351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-351)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bc1bd54834744ca8).

  <a id="reading-method-capi_bc1bd54834744ca8"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.crypto_make`](../../docs/core_catalog/bindings/crypto.lm2#L297)

  Create a context for supporting encryption. Keys, certificates, algorithms and other parameters will be set per context. More than one context can be created at one time. A cleanup will be automatically registered with the given pool to guarantee a graceful shutdown. NSS: currently no params are supported. OpenSSL: the params can have "engine" as a key, followed by an equal sign and a value.

  **Result:** APR_EINVAL if f, driver or pool is NULL. APR_ENOENGINE when the
  engine specified does not exist. APR_EINITENGINE if the engine cannot be
  initialised.

  **Call shape [`apr_crypto_make`](../../docs/core_catalog/bindings/crypto.lm2#L297):**

  ```lm2
  crypto.apr_util\crypto_make(input_f input_driver input_params input_pool)
  ```

  **C implementation:** [apr_crypto.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-387)

  Source: [apr_crypto.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-253) · [LMX adapter: crypto.lm2:280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-280) · [apr_crypto.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-269) · [LMX adapter: crypto.lm2:280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-280)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b7d698f2f353e928).

  <a id="reading-method-capi_b7d698f2f353e928"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.mbedtls_error_add`](../../docs/core_catalog/bindings/crypto.lm2#L10772)

  Combines a high-level and low-level error code together.

  **Call shape [`mbedtls_error_add`](../../docs/core_catalog/bindings/crypto.lm2#L10772):**

  ```lm2
  crypto.mbedtls\mbedtls_error_add(input_high input_low input_file input_line)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function can be called directly however it is usually
  called via the #MBEDTLS_ERROR_ADD macro.

  While a value of zero is not a negative error code, it is still an
  error code (that denotes success) and can be combined with both a
  negative error code or another value of zero.

  note: When invasive testing is enabled via #MBEDTLS_TEST_HOOKS, also try to
  call \link mbedtls_test_hook_error_add \endlink.

  </details>

  **Implementation in header:** [error.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-142) · [LMX adapter: crypto.lm2:10761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10761)

  Source: [error.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-124) · [LMX adapter: crypto.lm2:10761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10761) · [error.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-142) · [LMX adapter: crypto.lm2:10761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10761)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6dd8a6254ce9d6bd).

  <a id="reading-method-capi_6dd8a6254ce9d6bd"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10020)

  Translate the high-level part of an Mbed TLS error code into a string representation.

  **Result:** The string representation of the error code, or `NULL` if the error
  code is unknown.

  **Call shape [`mbedtls_high_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10020):**

  ```lm2
  crypto.mbedtls\mbedtls_high_level_strerr(input_error_code)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a const pointer to an un-modifiable string. The caller
  must not try to modify the string. It is intended to be used mostly for
  logging purposes.

  </details>

  **C implementation:** [error.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=en#line-174)

  Source: [error.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-167) · [LMX adapter: crypto.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10013) · [error.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-180) · [LMX adapter: crypto.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10013)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dbe9e1602f60d8f6).

  <a id="reading-method-capi_dbe9e1602f60d8f6"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10027)

  Translate the low-level part of an Mbed TLS error code into a string representation.

  **Result:** The string representation of the error code, or `NULL` if the error
  code is unknown.

  **Call shape [`mbedtls_low_level_strerr`](../../docs/core_catalog/bindings/crypto.lm2#L10027):**

  ```lm2
  crypto.mbedtls\mbedtls_low_level_strerr(input_error_code)
  ```

  <a id="worked-capi_55436e5495f22bfd"></a>
  **LMX example · `mbedtls_low_level_strerr`**

  Save the address returned by `mbedtls_low_level_strerr` and check it before accessing the data.

  ```lm2
  const: address :@char crypto.mbedtls\mbedtls_low_level_strerr(error_code)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a const pointer to an un-modifiable string. The caller
  must not try to modify the string. It is intended to be used mostly for
  logging purposes.

  </details>

  **C implementation:** [error.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=en#line-537)

  Source: [error.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-182) · [LMX adapter: crypto.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10013) · [error.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-195) · [LMX adapter: crypto.lm2:10013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10013)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55436e5495f22bfd).

  <a id="reading-method-capi_55436e5495f22bfd"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_ms_time`](../../docs/core_catalog/bindings/crypto.lm2#L20777)

  Get time in milliseconds.

  **Result:** Monotonically-increasing current time in milliseconds.

  **Call shape [`mbedtls_ms_time`](../../docs/core_catalog/bindings/crypto.lm2#L20777):**

  ```lm2
  crypto.mbedtls\mbedtls_ms_time()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Define MBEDTLS_PLATFORM_MS_TIME_ALT to be able to provide an
  alternative implementation

  warning: This function returns a monotonically-increasing time value from a
  start time that will differ from platform to platform, and possibly
  from run to run of the process.

  </details>

  **C implementation — source variants:** [platform_util.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=en#line-223) · [platform_util.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=en#line-245)

  Source: [platform_time.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=en#line-38) · [LMX adapter: crypto.lm2:20770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20770) · [platform_time.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=en#line-51) · [LMX adapter: crypto.lm2:20770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20770)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e70ef07f124a0ce).

  <a id="reading-method-capi_0e70ef07f124a0ce"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/crypto.lm2#L13092)

  Platform-specific implementation of gmtime_r()

  **Result:** Pointer to an object of type struct tm on success, otherwise
  NULL

  **Call shape [`mbedtls_platform_gmtime_r`](../../docs/core_catalog/bindings/crypto.lm2#L13092):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_gmtime_r(input_tt input_tm_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function is a thread-safe abstraction that behaves
  similarly to the gmtime_r() function from Unix/POSIX.

  Mbed TLS will try to identify the underlying platform and
  make use of an appropriate underlying implementation (e.g.
  gmtime_r() for POSIX and gmtime_s() for Windows). If this is
  not possible, then gmtime() will be used. In this case, calls
  from the library to gmtime() will be guarded by the mutex
  mbedtls_threading_gmtime_mutex if MBEDTLS_THREADING_C is
  enabled. It is recommended that calls from outside the library
  are also guarded by this mutex.

  If MBEDTLS_PLATFORM_GMTIME_R_ALT is defined, then Mbed TLS will
  unconditionally use the alternative implementation for
  mbedtls_platform_gmtime_r() supplied by the user at compile time.

  </details>

  **C implementation:** [platform_util.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=en#line-173)

  Source: [platform_util.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=en#line-213) · [LMX adapter: crypto.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13083) · [platform_util.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=en#line-239) · [LMX adapter: crypto.lm2:13083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13083)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6b2f5763e8b73b7a).

  <a id="reading-method-capi_6b2f5763e8b73b7a"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/crypto.lm2#L20547)

  Internal standard platform definitions

  **Call shape [`mbedtls_platform_std_nv_seed_read`](../../docs/core_catalog/bindings/crypto.lm2#L20547):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_std_nv_seed_read(input_buf input_buf_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Default implementations for the platform independent seed functions use
  standard libc file functions to read from and write to a pre-defined filename

  </details>

  **C implementation:** [platform.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-293)

  Source: [platform.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-290) · [platform.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-427) · [LMX adapter: crypto.lm2:20539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d367c1386a4f995b).

  <a id="reading-method-capi_d367c1386a4f995b"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/crypto.lm2#L20553)

  **Call shape [`mbedtls_platform_std_nv_seed_write`](../../docs/core_catalog/bindings/crypto.lm2#L20553):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_std_nv_seed_write(input_buf input_buf_len)
  ```

  **C implementation:** [platform.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-315)

  Source: [platform.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-429) · [LMX adapter: crypto.lm2:20539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4b933ec2da146217).

  <a id="reading-method-capi_4b933ec2da146217"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_teardown`](../../docs/core_catalog/bindings/crypto.lm2#L22388)

  This function performs any platform teardown operations.

  **Call shape [`mbedtls_platform_teardown`](../../docs/core_catalog/bindings/crypto.lm2#L22388):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_teardown(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Placeholder platform teardown that does nothing by default

  note: This function should be called after every other Mbed TLS module
  has been correctly freed using the appropriate free function.

  Its implementation is platform-specific, and unless
  platform-specific code is provided, it does nothing.

  note: The usage and necessity of this function is dependent on the platform.

  </details>

  **C implementation:** [platform.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-396)

  Source: [platform.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-393) · [platform.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-496) · [LMX adapter: crypto.lm2:22383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52430c5a0c28e91e).

  <a id="reading-method-capi_52430c5a0c28e91e"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_win32_snprintf`](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a95517ada293c9ca)

  For Windows (inc. MSYS2), we provide our own fixed implementation

  **Call form `mbedtls_platform_win32_snprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [platform.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-70)

  Source: [platform.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-233) · [LMX description: base_mbedtls.lmx:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_mbedtls.lmx&lang=en#line-948) · [platform.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-234) · [LMX description: base_mbedtls.lmx:948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_mbedtls.lmx&lang=en#line-948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a95517ada293c9ca).

  <a id="reading-method-capi_a95517ada293c9ca"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11969)

  For Older Windows (inc. MSYS2), we provide our own fixed implementation

  **Call shape [`mbedtls_platform_win32_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L11969):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_win32_vsnprintf(input_s input_n input_fmt input_arg)
  ```

  **C implementation:** [platform.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-115)

  Source: [platform.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-270) · [LMX adapter: crypto.lm2:11957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11957) · [platform.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-271) · [LMX adapter: crypto.lm2:11957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11957)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fb241eb1ecd9a86c).

  <a id="reading-method-capi_fb241eb1ecd9a86c"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_strerror`](../../docs/core_catalog/bindings/crypto.lm2#L10787)

  Translate an Mbed TLS error code into a string representation. The result is truncated if necessary and always includes a terminating null byte.

  **Call shape [`mbedtls_strerror`](../../docs/core_catalog/bindings/crypto.lm2#L10787):**

  ```lm2
  crypto.mbedtls\mbedtls_strerror(input_errnum input_buffer input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Provide a dummy implementation when MBEDTLS_ERROR_C is not defined

  </details>

  **C implementation — source variants:** [error.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=en#line-792) · [error.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=en#line-867)

  Source: [error.c:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ferror.c&lang=en#line-864) · [error.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ferror.h&lang=en#line-156) · [LMX adapter: crypto.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10777)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5d04f376721826ff).

  <a id="reading-method-capi_5d04f376721826ff"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.psa_register_se_driver`](../../docs/core_catalog/bindings/crypto.lm2#L11807)

  Register an external cryptoprocessor (secure element) driver.

  **Result:** #PSA_SUCCESS
  The driver was successfully registered. Applications can now
  use `location` to access keys through the methods passed to
  this function.
  #PSA_ERROR_BAD_STATE
  This function was called after the initialization of the
  cryptography module, and this implementation does not support
  driver registration at this stage.
  #PSA_ERROR_ALREADY_EXISTS
  There is already a registered driver for this value of `location.`
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  `methods->hal_version` is not supported by this implementation.
  #PSA_ERROR_INSUFFICIENT_MEMORY
  #PSA_ERROR_NOT_PERMITTED
  #PSA_ERROR_STORAGE_FAILURE
  #PSA_ERROR_DATA_CORRUPT

  **Call shape [`psa_register_se_driver`](../../docs/core_catalog/bindings/crypto.lm2#L11807):**

  ```lm2
  crypto.mbedtls\psa_register_se_driver(input_location input_methods)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is only intended to be used by driver code, not by
  application code. In implementations with separation between the
  PSA cryptography module and applications, this function should
  only be available to callers that run in the same memory space as
  the cryptography module, and should not be exposed to applications
  running in a different memory space.

  This function may be called before psa_crypto_init(). It is
  implementation-defined whether this function may be called
  after psa_crypto_init().

  location is a reserved value.

  note: Implementations store metadata about keys including the lifetime
  value, which contains the driver's location indicator. Therefore,
  from one instantiation of the PSA Cryptography
  library to the next one, if there is a key in storage with a certain
  lifetime value, you must always register the same driver (or an
  updated version that communicates with the same secure element)
  with the same location value.

  </details>

  **C implementation:** [psa_crypto_se.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_se.c&lang=en#line-291)

  Source: [crypto_se_driver.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_se_driver.h&lang=en#line-1321) · [LMX adapter: crypto.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11788) · [crypto_se_driver.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_se_driver.h&lang=en#line-1373) · [LMX adapter: crypto.lm2:11788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11788)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_196ab36abff0c89d).

  <a id="reading-method-capi_196ab36abff0c89d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.misuse`](../../docs/core_catalog/bindings/crypto.lm2#L8100)

  **Call shape [`sodium_misuse`](../../docs/core_catalog/bindings/crypto.lm2#L8100):**

  ```lm2
  crypto.libsodium\misuse()
  ```

  **C implementation:** [core.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=en#line-192)

  Source: [core.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcore.h&lang=en#line-21) · [LMX adapter: crypto.lm2:8096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8096)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b6e9e06b2fbae2d6).

  <a id="reading-method-capi_b6e9e06b2fbae2d6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Meaning and use |
| --- | --- |
| `driver`, `name`, `params`, `result`, `pool` | `driver_name` reads a driver. `get_driver` selects one by `name` and `params`, outputs it through `driver` and error details through `result`; storage belongs to `pool`. |
| `data`, `val`, `reset` | Timer state: `get_timer` returns milliseconds and restarts timing when `reset` is set; `get_delay` returns status −1/0/1/2, while `get_final_delay` returns the configured final delay in milliseconds. |
| `feature`, `string` | `feature` names the feature to check. `string` receives the version: at least 9 bytes for the short form or 18 for the full form. |

`runtime_has_*`, `version_get_number` and `interruptible_get_max_ops` take no arguments and return the corresponding environment property.

- [`crypto.crypto_driver_name`](../../docs/core_catalog/bindings/crypto.lm2#L479)

  Return the name of the driver.

  **Result:** The name of the driver.

  **Call shape [`apr_crypto_driver_name`](../../docs/core_catalog/bindings/crypto.lm2#L479):**

  ```lm2
  crypto.apr_util\crypto_driver_name(input_driver)
  ```

  **C implementation:** [apr_crypto.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-353)

  Source: [apr_crypto.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-234) · [LMX adapter: crypto.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-472) · [apr_crypto.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-240) · [LMX adapter: crypto.lm2:472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-472)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a58740df68124be2).

  <a id="reading-method-capi_a58740df68124be2"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.crypto_get_driver`](../../docs/core_catalog/bindings/crypto.lm2#L346)

  Get the driver struct for a name

  **Result:** APR_SUCCESS for success
  APR_ENOTIMPL for no driver (when DSO not enabled)
  APR_EDSOOPEN if DSO driver file can't be opened
  APR_ESYMNOTFOUND if the driver file doesn't contain a driver

  **Call shape [`apr_crypto_get_driver`](../../docs/core_catalog/bindings/crypto.lm2#L346):**

  ```lm2
  crypto.apr_util\crypto_get_driver(input_driver input_name input_params input_result input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NSS: the params can have "dir", "key3", "cert7" and "secmod"
  keys, each followed by an equal sign and a value. Such key/value pairs can
  be delimited by space or tab. If the value contains a space, surround the
  whole key value pair in quotes: "dir=My Directory".
  OpenSSL: currently no params are supported.

  </details>

  **C implementation:** [apr_crypto.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-241)

  Source: [apr_crypto.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-211) · [LMX adapter: crypto.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-331) · [apr_crypto.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-229) · [LMX adapter: crypto.lm2:331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-331)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4f6df5af38a9d3e8).

  <a id="reading-method-capi_4f6df5af38a9d3e8"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/crypto.lm2#L21047)

  Get the status of delays (Memory helper: number of delays passed.)

  **Result:** -1 if cancelled (fin_ms = 0),
  0 if none of the delays are passed,
  1 if only the intermediate delay is passed,
  2 if the final delay is passed.

  **Call shape [`mbedtls_timing_get_delay`](../../docs/core_catalog/bindings/crypto.lm2#L21047):**

  ```lm2
  crypto.mbedtls\mbedtls_timing_get_delay(input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get number of delays expired

  </details>

  **C implementation:** [timing.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-121)

  Source: [timing.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-118) · [timing.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=en#line-65) · [LMX adapter: crypto.lm2:21039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21039)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_924d8cd39fcbc1f8).

  <a id="reading-method-capi_924d8cd39fcbc1f8"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/crypto.lm2#L21518)

  Get the final timing delay

  **Result:** Final timing delay in milliseconds.

  **Call shape [`mbedtls_timing_get_final_delay`](../../docs/core_catalog/bindings/crypto.lm2#L21518):**

  ```lm2
  crypto.mbedtls\mbedtls_timing_get_final_delay(input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the final delay.

  </details>

  **C implementation:** [timing.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-146)

  Source: [timing.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-143) · [timing.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=en#line-79) · [LMX adapter: crypto.lm2:21510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad1a3cd7971e56f9).

  <a id="reading-method-capi_ad1a3cd7971e56f9"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/crypto.lm2#L20534)

  Internal use

  **Result:** Elapsed time since the previous reset in ms. When
  restarting, this is always 0.

  **Call shape [`mbedtls_timing_get_timer`](../../docs/core_catalog/bindings/crypto.lm2#L20534):**

  ```lm2
  crypto.mbedtls\mbedtls_timing_get_timer(input_val input_reset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the elapsed time in milliseconds

  warning: May change without notice

  note: To initialize a timer, call this function with reset=1.

  Determining the elapsed time and resetting the timer is not
  atomic on all platforms, so after the sequence
  `{ get_timer(1); ...; time1 = get_timer(1); ...; time2 =
  get_timer(0) }` the value time1+time2 is only approximately
  the delay since the first reset.

  </details>

  **C implementation — source variants:** [timing.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-64) · [timing.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-84)

  Source: [timing.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-43) · [timing.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=en#line-46) · [LMX adapter: crypto.lm2:20525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e12ae3b14864aeb).

  <a id="reading-method-capi_6e12ae3b14864aeb"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_version_check_feature`](../../docs/core_catalog/bindings/crypto.lm2#L9928)

  Check if support for a feature was compiled into this Mbed TLS binary. This allows you to see at runtime if the library was for instance compiled with or without Multi-threading support.

  **Result:** 0 if the feature is present,
  -1 if the feature is not present and
  -2 if support for feature checking as a whole was not
  compiled in.

  **Call shape [`mbedtls_version_check_feature`](../../docs/core_catalog/bindings/crypto.lm2#L9928):**

  ```lm2
  crypto.mbedtls\mbedtls_version_check_feature(input_feature)
  ```

  <a id="worked-capi_13985606d745bab4"></a>
  **LMX example · `mbedtls_version_check_feature`**

  Check whether this build includes the feature named by `feature`, for example `MBEDTLS_AES_C`.

  ```lm2
  int:
      status := crypto.mbedtls\mbedtls_version_check_feature(feature)
      present := status = 0
      checkUnavailable := status = -2
  ```

  Zero confirms the feature is present. A result of −1 means it is absent. A result of −2 means this build lacks feature checking.

  <details>
  <summary>Details from the library documentation</summary>

  note: only checks against defines in the sections "System
  support", "Mbed TLS modules" and "Mbed TLS feature
  support" in mbedtls_config.h

  </details>

  **C implementation:** [version_features.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion_features.c&lang=en#line-829)

  Source: [version.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-53) · [LMX adapter: crypto.lm2:9919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9919) · [version.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-70) · [LMX adapter: crypto.lm2:9919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-9919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_13985606d745bab4).

  <a id="reading-method-capi_13985606d745bab4"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_version_get_number`](../../docs/core_catalog/bindings/crypto.lm2#L20927)

  Get the version number.

  **Result:** The constructed version number in the format
  MMNNPP00 (Major, Minor, Patch).

  **LMX example:**

  ```lm2
  crypto.mbedtls\mbedtls_version_get_number()
  ```

  Expected result — `50726656`.

  **Call shape [`mbedtls_version_get_number`](../../docs/core_catalog/bindings/crypto.lm2#L20927):**

  ```lm2
  crypto.mbedtls\mbedtls_version_get_number()
  ```

  **C implementation:** [version.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion.c&lang=en#line-15)

  Source: [version.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-26) · [LMX adapter: crypto.lm2:20920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20920) · [version.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-32) · [LMX adapter: crypto.lm2:20920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b30b8cb798a1ae9c).

  <a id="reading-method-capi_b30b8cb798a1ae9c"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_version_get_string`](../../docs/core_catalog/bindings/crypto.lm2#L21065)

  Get the version string ("x.y.z").

  **Call shape [`mbedtls_version_get_string`](../../docs/core_catalog/bindings/crypto.lm2#L21065):**

  ```lm2
  crypto.mbedtls\mbedtls_version_get_string(input_string)
  ```

  **C implementation:** [version.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion.c&lang=en#line-20)

  Source: [version.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-34) · [LMX adapter: crypto.lm2:21060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21060) · [version.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-40) · [LMX adapter: crypto.lm2:21060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21060)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad1d7639d668cf5d).

  <a id="reading-method-capi_ad1d7639d668cf5d"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/crypto.lm2#L21072)

  Get the full version string ("Mbed TLS x.y.z").

  **Call shape [`mbedtls_version_get_string_full`](../../docs/core_catalog/bindings/crypto.lm2#L21072):**

  ```lm2
  crypto.mbedtls\mbedtls_version_get_string_full(input_string)
  ```

  **C implementation:** [version.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fversion.c&lang=en#line-26)

  Source: [version.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-42) · [LMX adapter: crypto.lm2:21060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21060) · [version.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fversion.h&lang=en#line-51) · [LMX adapter: crypto.lm2:21060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21060)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e39261eb26b6e862).

  <a id="reading-method-capi_e39261eb26b6e862"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L20939)

  Get the maximum number of ops allowed to be executed by an interruptible function in a single call. This will return the last value set by psa_interruptible_set_max_ops() or #PSA_INTERRUPTIBLE_MAX_OPS_UNLIMITED if that function has never been called.

  **Result:** Maximum number of ops allowed to be
  executed by an interruptible function in a
  single call.

  **Call shape [`psa_interruptible_get_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L20939):**

  ```lm2
  crypto.mbedtls\psa_interruptible_get_max_ops()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  </details>

  **C implementation:** [psa_crypto.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3590)

  Source: [crypto.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4509) · [LMX adapter: crypto.lm2:20930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20930) · [crypto.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4526) · [LMX adapter: crypto.lm2:20930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20930)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2806cd90cb49d90f).

  <a id="reading-method-capi_2806cd90cb49d90f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_armcrypto`](../../docs/core_catalog/bindings/crypto.lm2#L6249)

  **Call shape [`sodium_runtime_has_armcrypto`](../../docs/core_catalog/bindings/crypto.lm2#L6249):**

  ```lm2
  crypto.libsodium\runtime_has_armcrypto()
  ```

  **C implementation:** [runtime.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-337)

  Source: [runtime.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-15) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b86173be463e3863).

  <a id="reading-method-capi_b86173be463e3863"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_avx`](../../docs/core_catalog/bindings/crypto.lm2#L6254)

  **Call shape [`sodium_runtime_has_avx`](../../docs/core_catalog/bindings/crypto.lm2#L6254):**

  ```lm2
  crypto.libsodium\runtime_has_avx()
  ```

  **C implementation:** [runtime.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-367)

  Source: [runtime.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0acb62567b9b5e24).

  <a id="reading-method-capi_0acb62567b9b5e24"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_avx2`](../../docs/core_catalog/bindings/crypto.lm2#L6259)

  **Call shape [`sodium_runtime_has_avx2`](../../docs/core_catalog/bindings/crypto.lm2#L6259):**

  ```lm2
  crypto.libsodium\runtime_has_avx2()
  ```

  **C implementation:** [runtime.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-373)

  Source: [runtime.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3319ddff1a1b6cd7).

  <a id="reading-method-capi_3319ddff1a1b6cd7"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_avx512f`](../../docs/core_catalog/bindings/crypto.lm2#L6264)

  **Call shape [`sodium_runtime_has_avx512f`](../../docs/core_catalog/bindings/crypto.lm2#L6264):**

  ```lm2
  crypto.libsodium\runtime_has_avx512f()
  ```

  **C implementation:** [runtime.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-379)

  Source: [runtime.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_23f4c5c1d34583dc).

  <a id="reading-method-capi_23f4c5c1d34583dc"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_neon`](../../docs/core_catalog/bindings/crypto.lm2#L6269)

  **Call shape [`sodium_runtime_has_neon`](../../docs/core_catalog/bindings/crypto.lm2#L6269):**

  ```lm2
  crypto.libsodium\runtime_has_neon()
  ```

  **C implementation:** [runtime.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-331)

  Source: [runtime.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-12) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2d11267ce918bf82).

  <a id="reading-method-capi_2d11267ce918bf82"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_pclmul`](../../docs/core_catalog/bindings/crypto.lm2#L6274)

  **Call shape [`sodium_runtime_has_pclmul`](../../docs/core_catalog/bindings/crypto.lm2#L6274):**

  ```lm2
  crypto.libsodium\runtime_has_pclmul()
  ```

  **C implementation:** [runtime.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-385)

  Source: [runtime.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-39) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4270b6461070611c).

  <a id="reading-method-capi_4270b6461070611c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_rdrand`](../../docs/core_catalog/bindings/crypto.lm2#L6279)

  **Call shape [`sodium_runtime_has_rdrand`](../../docs/core_catalog/bindings/crypto.lm2#L6279):**

  ```lm2
  crypto.libsodium\runtime_has_rdrand()
  ```

  **C implementation:** [runtime.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-397)

  Source: [runtime.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-45) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2df2816a3a1b38a0).

  <a id="reading-method-capi_2df2816a3a1b38a0"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_sse2`](../../docs/core_catalog/bindings/crypto.lm2#L6284)

  **Call shape [`sodium_runtime_has_sse2`](../../docs/core_catalog/bindings/crypto.lm2#L6284):**

  ```lm2
  crypto.libsodium\runtime_has_sse2()
  ```

  **C implementation:** [runtime.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-343)

  Source: [runtime.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a1c33c4928cdcb4).

  <a id="reading-method-capi_8a1c33c4928cdcb4"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_sse3`](../../docs/core_catalog/bindings/crypto.lm2#L6289)

  **Call shape [`sodium_runtime_has_sse3`](../../docs/core_catalog/bindings/crypto.lm2#L6289):**

  ```lm2
  crypto.libsodium\runtime_has_sse3()
  ```

  **C implementation:** [runtime.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-349)

  Source: [runtime.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ad4b527602306498).

  <a id="reading-method-capi_ad4b527602306498"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_sse41`](../../docs/core_catalog/bindings/crypto.lm2#L6294)

  **Call shape [`sodium_runtime_has_sse41`](../../docs/core_catalog/bindings/crypto.lm2#L6294):**

  ```lm2
  crypto.libsodium\runtime_has_sse41()
  ```

  **C implementation:** [runtime.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-361)

  Source: [runtime.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-27) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4dbae95d4824451f).

  <a id="reading-method-capi_4dbae95d4824451f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.runtime_has_ssse3`](../../docs/core_catalog/bindings/crypto.lm2#L6299)

  **Call shape [`sodium_runtime_has_ssse3`](../../docs/core_catalog/bindings/crypto.lm2#L6299):**

  ```lm2
  crypto.libsodium\runtime_has_ssse3()
  ```

  **C implementation:** [runtime.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=en#line-355)

  Source: [runtime.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf18d33646c49e2c).

  <a id="reading-method-capi_cf18d33646c49e2c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

<a id="example-capi_b30b8cb798a1ae9c"></a>
#### LMX example · `mbedtls_version_get_number`

An Mbed TLS version occupies four bytes. Release 3.6.7 has the value `0x03060700`.

```lm2
MbedMajorVersion:
    return: uint
    run:
        version :uint crypto.mbedtls\mbedtls_version_get_number()
        return: version >> 24
```

Shifting right by 24 bits leaves 3, the major version of the library.

[`mbedtls_version_get_number`](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b30b8cb798a1ae9c) · [Reference inputs](../../docs/core_catalog/bindings/base_mbedtls.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/base_mbedtls.help.lm2#L57)

**Practical examples**

- [Represent binary bytes as Base64 text](../../docs/core_catalog/bindings/help/base_mbedtls.md#scenario-more_systems_mbedtls_base64)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`pool` owns APR crypto initialization state. Psa_crypto_init and sodium_init take no arguments.

- [`crypto.crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L456)

  Perform once-only initialisation. Call once only.

  **Result:** APR_NOTIMPL in case of no crypto support.

  **Call shape [`apr_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L456):**

  ```lm2
  crypto.apr_util\crypto_init(input_pool)
  ```

  <a id="worked-capi_9fc638f157ca79a3"></a>
  **LMX example · `apr_crypto_init`**

  Call `crypto_init` once and compare the status with the one expected for this case.

  ```lm2
  observed :crypto.apr_util\apr_status_t crypto.apr_util\crypto_init(pool)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [apr_crypto.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-94)

  Source: [apr_crypto.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-172) · [LMX adapter: crypto.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-449) · [apr_crypto.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-178) · [LMX adapter: crypto.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-449)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9fc638f157ca79a3).

  <a id="reading-method-capi_9fc638f157ca79a3"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`crypto.psa_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L20863)

  Library initialization.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription

  **Upstream usage excerpt:**

  ```c
  int main(void)
  {
      psa_status_t status = PSA_SUCCESS;

      /* Initialize the PSA crypto library. */
      PSA_CHECK(psa_crypto_init());

      /* Run the demo */
      PSA_CHECK(hmac_demo());

      /* Deinitialize the PSA crypto library. */
      mbedtls_psa_crypto_free();

  ```

  Example license — Apache-2.0.

  **Call shape [`psa_crypto_init`](../../docs/core_catalog/bindings/crypto.lm2#L20863):**

  ```lm2
  crypto.mbedtls\psa_crypto_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Applications must call this function before calling any other
  function in this module.

  Applications may call this function more than once. Once a call
  succeeds, subsequent calls are guaranteed to succeed.

  If the application calls other functions before calling psa_crypto_init(),
  the behavior is undefined. Implementations are encouraged to either perform
  the operation as if the library had been initialized or to return
  #PSA_ERROR_BAD_STATE or some other applicable error. In particular,
  implementations should not return a success status if the lack of
  initialization may have security implications, for example due to improper
  seeding of the random number generator.

  </details>

  **C implementation:** [psa_crypto.c:8611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8611)

  Source: [crypto.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-78) · [LMX adapter: crypto.lm2:20852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20852) · [crypto.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-106) · [LMX adapter: crypto.lm2:20852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20852)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7fe679f8d7ddb9d9).

  <a id="reading-method-capi_7fe679f8d7ddb9d9"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.init`](../../docs/core_catalog/bindings/crypto.lm2#L6430)

  **Call shape [`sodium_init`](../../docs/core_catalog/bindings/crypto.lm2#L6430):**

  ```lm2
  crypto.libsodium\init()
  ```

  **C implementation:** [core.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=en#line-28)

  Source: [core.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcore.h&lang=en#line-12) · [LMX adapter: crypto.lm2:6395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_868b576cb986a044).

  <a id="reading-method-capi_868b576cb986a044"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

  <a id="scenario-more_systems_sodium_authentication"></a>
  **Verify a message with a keyed authentication tag**

  Create an HMAC-SHA-256 tag for amount=10 using a fixed example key. HMAC binds a tag to both the message and a secret key.

  ```lm3
  include: "../bindings/crypto.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_libsodium.lm2"

  MoreSystemsSodiumAuthentication:
      return: int
      run:
          key :[base_libsodium.crypto_auth_hmacsha256_KEYBYTES()]uchar
          tag :[base_libsodium.crypto_auth_hmacsha256_BYTES()]uchar
          message :[]uchar [97 109 111 117 110 116 61 49 48 0]
          standard.assert(crypto.libsodium\init() >= 0)
          i :uint 0
          while: i < base_libsodium.crypto_auth_hmacsha256_KEYBYTES()
              key[i] := i
              i += 1
          standard.assert(crypto.libsodium\crypto_auth_hmacsha256(@tag[0] @message[0] 9 @key[0]) = 0)
          standard.assert(crypto.libsodium\crypto_auth_hmacsha256_verify(@tag[0] @message[0] 9 @key[0]) = 0)
          message[8] := 57
          standard.assert(crypto.libsodium\crypto_auth_hmacsha256_verify(@tag[0] @message[0] 9 @key[0]) != 0)
          crypto.libsodium\memzero(@key[0] base_libsodium.crypto_auth_hmacsha256_KEYBYTES())
          i := 0
          while: i < base_libsodium.crypto_auth_hmacsha256_KEYBYTES()
              standard.assert(key[i] = 0)
              i += 1
          standard.puts("HMAC: original accepted, changed amount rejected")
          return: 0
  ```

  The original message verifies, but changing the final digit is rejected. Clear the key bytes with sodium_memzero after checking.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sodium_authentication.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sodium_authentication.lm3&lang=en&ref=main#line-1)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Meaning and use |
| --- | --- |
| `exit_func`, `fprintf_func`, `printf_func`, `setbuf_func`, `snprintf_func`, `vsnprintf_func`, `time_func` | Functions Mbed TLS uses for exit, formatted output, stream buffering and time. |
| `nv_seed_read_func`, `nv_seed_write_func` | Functions to read/write the seed in persistent storage. |
| `mutex_init`, `mutex_free`, `mutex_lock`, `mutex_unlock` | Matching mutex initialization, release, lock and unlock functions. |
| `data`, `int_ms`, `fin_ms` | Timer state and intermediate/final delays in milliseconds. `fin_ms = 0` cancels the timer. |
| `threshold`, `max_ops` | Diagnostic threshold; `max_ops` limits work between resumptions of an interruptible PSA operation. |
| `ctx`, `handler` | Platform state to initialize and sodium callback for critical API misuse. |

- [`crypto.mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/crypto.lm2#L10038)

  Set the threshold error level to handle globally all debug output. Debug messages that have a level over the threshold value are discarded. (Default value: 0 = No debug )

  **Call shape [`mbedtls_debug_set_threshold`](../../docs/core_catalog/bindings/crypto.lm2#L10038):**

  ```lm2
  crypto.mbedtls\mbedtls_debug_set_threshold(input_threshold)
  ```

  **C implementation:** [debug.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdebug.c&lang=en#line-36)

  Source: [debug.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdebug.h&lang=en#line-135) · [LMX adapter: crypto.lm2:10031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10031) · [debug.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdebug.h&lang=en#line-150) · [LMX adapter: crypto.lm2:10031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10031)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3fde5b7a89e82022).

  <a id="reading-method-capi_3fde5b7a89e82022"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/crypto.lm2#L10363)

  This function dynamically configures the exit function that is called when the mbedtls_exit() function is invoked by the library.

  **Result:** `0` on success.

  **Call shape [`mbedtls_platform_set_exit`](../../docs/core_catalog/bindings/crypto.lm2#L10363):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_exit(input_exit_func)
  ```

  <a id="worked-capi_0e5afdb261fc146b"></a>
  **LMX example · `mbedtls_platform_set_exit`**

  Check whether `mbedtls_platform_set_exit` succeeded.

  ```lm2
  int:
      status := crypto.mbedtls\mbedtls_platform_set_exit(exit_func)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [platform.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-254)

  Source: [platform.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-355) · [LMX adapter: crypto.lm2:10355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10355) · [platform.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-364) · [LMX adapter: crypto.lm2:10355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e5afdb261fc146b).

  <a id="reading-method-capi_0e5afdb261fc146b"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/crypto.lm2#L10376)

  This function dynamically configures the fprintf function that is called when the mbedtls_fprintf() function is invoked by the library.

  **Result:** `0.`

  **Call shape [`mbedtls_platform_set_fprintf`](../../docs/core_catalog/bindings/crypto.lm2#L10376):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_fprintf(input_fprintf_func)
  ```

  **C implementation:** [platform.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-210)

  Source: [platform.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-178) · [LMX adapter: crypto.lm2:10368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10368) · [platform.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-187) · [LMX adapter: crypto.lm2:10368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5e4a53a88ba89427).

  <a id="reading-method-capi_5e4a53a88ba89427"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/crypto.lm2#L11056)

  This function allows configuring custom seed file writing and reading functions.

  **Result:** `0` on success.

  **Call shape [`mbedtls_platform_set_nv_seed`](../../docs/core_catalog/bindings/crypto.lm2#L11056):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_nv_seed(input_nv_seed_read_func input_nv_seed_write_func)
  ```

  **C implementation:** [platform.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-371)

  Source: [platform.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-436) · [LMX adapter: crypto.lm2:11045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11045) · [platform.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-445) · [LMX adapter: crypto.lm2:11045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11045)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_859d35ed1eed726b).

  <a id="reading-method-capi_859d35ed1eed726b"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/crypto.lm2#L10389)

  This function dynamically configures the snprintf function that is called when the mbedtls_snprintf() function is invoked by the library.

  **Result:** `0` on success.

  **Call shape [`mbedtls_platform_set_printf`](../../docs/core_catalog/bindings/crypto.lm2#L10389):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_printf(input_printf_func)
  ```

  **C implementation:** [platform.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-185)

  Source: [platform.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-204) · [LMX adapter: crypto.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10381) · [platform.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-213) · [LMX adapter: crypto.lm2:10381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_75eb93e0d3ae6e79).

  <a id="reading-method-capi_75eb93e0d3ae6e79"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/crypto.lm2#L10401)

  Dynamically configure the function that is called when the mbedtls_setbuf() function is called by the library.

  **Result:** `0`

  **Call shape [`mbedtls_platform_set_setbuf`](../../docs/core_catalog/bindings/crypto.lm2#L10401):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_setbuf(input_setbuf_func)
  ```

  **C implementation:** [platform.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-232)

  Source: [platform.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-319) · [LMX adapter: crypto.lm2:10394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10394) · [platform.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-328) · [LMX adapter: crypto.lm2:10394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10394)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2c925460bbab5ae3).

  <a id="reading-method-capi_2c925460bbab5ae3"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L10414)

  This function allows configuring a custom snprintf function pointer.

  **Result:** `0` on success.

  **Call shape [`mbedtls_platform_set_snprintf`](../../docs/core_catalog/bindings/crypto.lm2#L10414):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_snprintf(input_snprintf_func)
  ```

  **C implementation:** [platform.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-104)

  Source: [platform.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-240) · [LMX adapter: crypto.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10406) · [platform.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-248) · [LMX adapter: crypto.lm2:10406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10406)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4699a9ae92cc9962).

  <a id="reading-method-capi_4699a9ae92cc9962"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_time`](../../docs/core_catalog/bindings/crypto.lm2#L10426)

  Set your own time function pointer

  **Result:** 0

  **Call shape [`mbedtls_platform_set_time`](../../docs/core_catalog/bindings/crypto.lm2#L10426):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_time(input_time_func)
  ```

  **C implementation:** [platform.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-279)

  Source: [platform_time.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=en#line-59) · [LMX adapter: crypto.lm2:10419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10419) · [platform_time.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_time.h&lang=en#line-66) · [LMX adapter: crypto.lm2:10419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2cb42b4617126a04).

  <a id="reading-method-capi_2cb42b4617126a04"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L10439)

  Set your own snprintf function pointer

  **Result:** `0`

  **Call shape [`mbedtls_platform_set_vsnprintf`](../../docs/core_catalog/bindings/crypto.lm2#L10439):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_set_vsnprintf(input_vsnprintf_func)
  ```

  **C implementation:** [platform.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-160)

  Source: [platform.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-278) · [LMX adapter: crypto.lm2:10431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10431) · [platform.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-285) · [LMX adapter: crypto.lm2:10431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10431)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dc5969637af2b5b).

  <a id="reading-method-capi_1dc5969637af2b5b"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_platform_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22379)

  This function performs any platform-specific initialization operations.

  **Result:** `0` on success.

  **Call shape [`mbedtls_platform_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22379):**

  ```lm2
  crypto.mbedtls\mbedtls_platform_setup(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Placeholder platform setup that does nothing by default

  note: This function should be called before any other library functions.

  Its implementation is platform-specific, and unless
  platform-specific code is provided, it does nothing.

  note: The usage and necessity of this function is dependent on the platform.

  </details>

  **C implementation:** [platform.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-386)

  Source: [platform.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-383) · [platform.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-480) · [LMX adapter: crypto.lm2:22372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22372)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8271615f3b979f53).

  <a id="reading-method-capi_8271615f3b979f53"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/crypto.lm2#L11679)

  Set your alternate threading implementation function pointers and initialize global mutexes. If used, this function must be called once in the main thread before any other Mbed TLS function is called, and mbedtls_threading_free_alt() must be called once in the main thread after all other Mbed TLS functions.

  **Call shape [`mbedtls_threading_set_alt`](../../docs/core_catalog/bindings/crypto.lm2#L11679):**

  ```lm2
  crypto.mbedtls\mbedtls_threading_set_alt(input_mutex_init input_mutex_free input_mutex_lock input_mutex_unlock)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mutex_free must free any resources associated
  with the mutex..
  mutex_init has already been called but
  mutex_free has not been called yet.
  The behavior is undefined if the mutex was not
  initialized, if it has already been destroyed, or if
  it is currently locked by the calling thread.

  Set functions pointers and initialize global mutexes

  warning: `mutex_init` and `mutex_free` don't return a status code.
  If `mutex_init` fails, it should leave the mutex in
  a state such that `mutex_lock` will reliably return
  #MBEDTLS_ERR_THREADING_MUTEX_ERROR called on this mutex,
  and `mutex_free` will do nothing.

  </details>

  **C implementation:** [threading.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=en#line-133)

  Source: [threading.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=en#line-130) · [threading.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fthreading.h&lang=en#line-46) · [LMX adapter: crypto.lm2:11656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f91e297c0d45dc6).

  <a id="reading-method-capi_9f91e297c0d45dc6"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/crypto.lm2#L11952)

  Set a pair of delays to watch (See `mbedtls_timing_get_delay`().)

  **Call shape [`mbedtls_timing_set_delay`](../../docs/core_catalog/bindings/crypto.lm2#L11952):**

  ```lm2
  crypto.mbedtls\mbedtls_timing_set_delay(input_data input_int_ms input_fin_ms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set delays to watch

  note: To set a single delay, either use `mbedtls_timing_set_timer`
  directly or use this function with int_ms == fin_ms.

  </details>

  **C implementation:** [timing.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-106)

  Source: [timing.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Ftiming.c&lang=en#line-103) · [timing.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Ftiming.h&lang=en#line-49) · [LMX adapter: crypto.lm2:11944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3ea520e1c65e48fa).

  <a id="reading-method-capi_3ea520e1c65e48fa"></a>

  [Explore: How secure connections authenticate peers and carry data](../read.html?doc=html/reading/ssh-files.en.md&lang=en)

- [`crypto.psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L22820)

  Set the maximum number of ops allowed to be executed by an interruptible function in a single call.

  **Call shape [`psa_interruptible_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L22820):**

  ```lm2
  crypto.mbedtls\psa_interruptible_set_max_ops(input_max_ops)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_sign_interruptible_get_num_ops() and
  psa_verify_interruptible_get_num_ops() are
  provided to help with tuning this value.

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  note: The time taken to execute a single op is
  implementation specific and depends on
  software, hardware, the algorithm, key type and
  curve chosen. Even within a single operation,
  successive ops can take differing amounts of
  time. The only guarantee is that lower values
  for `max_ops` means functions will block for a
  lesser maximum amount of time. The functions
  note: This value defaults to
  #PSA_INTERRUPTIBLE_MAX_OPS_UNLIMITED, which
  means the whole operation will be done in one
  go, regardless of the number of ops required.

  note: If more ops are needed to complete a
  computation, #PSA_OPERATION_INCOMPLETE will be
  returned by the function performing the
  computation. It is then the caller's
  responsibility to either call again with the
  same operation context until it returns 0 or an
  error code; or to call the relevant abort
  function if the answer is no longer required.

  note: The interpretation of `max_ops` is also
  implementation defined. On a hard real time
  system, this can indicate a hard deadline, as a
  real-time system needs a guarantee of not
  spending more than X time, however care must be
  taken in such an implementation to avoid the
  situation whereby calls just return, not being
  able to do any actual work within the allotted
  time.  On a non-real-time system, the
  implementation can be more relaxed, but again
  whether this number should be interpreted as as
  hard or soft limit or even whether a less than
  or equals as regards to ops executed in a
  single call is implementation defined.

  note: For keys in local storage when no accelerator
  driver applies, please see also the
  documentation for `mbedtls_ecp_set_max_ops`(),
  which is the internal implementation in these
  cases.

  warning: With implementations that interpret this number
  as a hard limit, setting this number too small
  may result in an infinite loop, whereby each
  call results in immediate return with no ops
  done (as there is not enough time to execute
  any), and thus no result will ever be achieved.

  note: This only applies to functions whose
  documentation mentions they may return
  #PSA_OPERATION_INCOMPLETE.

  </details>

  **C implementation:** [psa_crypto.c:3585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3585)

  Source: [crypto.h:4435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4435) · [LMX adapter: crypto.lm2:22814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22814) · [crypto.h:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4507) · [LMX adapter: crypto.lm2:22814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22814)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_923d8f7dba1abf88).

  <a id="reading-method-capi_923d8f7dba1abf88"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.set_misuse_handler`](../../docs/core_catalog/bindings/crypto.lm2#L8363)

  LCOV_EXCL_STOP

  **Call shape [`sodium_set_misuse_handler`](../../docs/core_catalog/bindings/crypto.lm2#L8363):**

  ```lm2
  crypto.libsodium\set_misuse_handler(input_handler)
  ```

  **C implementation:** [core.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=en#line-209)

  Source: [core.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcore.c&lang=en#line-206) · [core.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcore.h&lang=en#line-18) · [LMX adapter: crypto.lm2:8356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_39977212e73887f4).

  <a id="reading-method-capi_39977212e73887f4"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
