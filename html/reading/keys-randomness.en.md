<details>
<summary>Related materials (16)</summary>

- [LMX adapter: crypto.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26058)
- [LMX adapter: crypto.lm2:26100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26100)
- [C source: monocypher-ed25519.h:106 (monocypher: crypto\_sha512\_hkdf\_expand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-106)
- [C source: monocypher-ed25519.h:109 (monocypher: crypto\_sha512\_hkdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-109)
- [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array)
- [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator)
- [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography)
- [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF)
- [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function)
- [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS)
- [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29)
- [Wikipedia: PBKDF2](https://en.wikipedia.org/wiki/PBKDF2)
- [Repository: monocypher: crypto\_sha512\_hkdf\_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)
- [Repository: monocypher: crypto\_sha512\_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)
- [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)
- [Repository: libsodium](https://github.com/jedisct1/libsodium)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Networks and secure communication / Cryptographic mechanisms](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-security) · [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-keys-randomness) · [How random and low-discrepancy sequences explore possible outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-connection-keys-randomness)

<a id="reading-content"></a>

# Where keys come from and why security needs special randomness

Random dots in a picture and a secret key have different requirements. An attractive distribution does not establish that the next result is unpredictable.

## Unpredictability matters more than appearance

A PRNG (pseudorandom number generator) computes a sequence of apparently random values from an internal state. This suits simulations and reproducible experiments. A CSPRNG (cryptographically secure PRNG) additionally aims to prevent an observer from predicting future values from past output, under the algorithm’s assumptions and with suitable initialisation. Its starting state needs sufficient entropy: uncertainty from that observer’s perspective. Keys need an appropriate system randomness source, not startup time or a short manually chosen seed. Statistical distribution tests do not establish resistance to an observer attempting to recover the generator’s internal state.

<a id="reading-connection-encryption"></a>

[Encryption](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-content) is a case where predictable keys or incorrect nonce use can break the scheme's guarantees.

<a id="reading-figure-1"></a>

![A secret key starts with a suitable source](images/keys-randomness-1.en.svg)

This shows the source’s role; the concrete API defines seeding and CSPRNG guarantees.

<a id="reading-quote-1"></a>

Cryptographic use imposes a stronger contract than merely producing values that appear statistically varied.

> with properties that make it suitable for use in cryptography

[with properties that make it suitable for use…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=A%20cryptographically%20secure%20pseudorandom%20number%20generator%20%28CSPRNG%29).


## A KDF transforms input material

A key derivation function (KDF) derives keys from input material with specified parameters and purposes. HKDF derives separate keys from one input secret using labels for their intended contexts; a password-based KDF increases password-guessing cost. A salt need not be secret: it separates identical passwords across records. No KDF can turn an input already known to an adversary into an unknown secret.

<a id="reading-connection-random-sampling"></a>

[Random sampling](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-content) shows why a reproducible simulation generator and a secret-key source serve different purposes.

<a id="reading-figure-2"></a>

![Different purposes receive different keys](images/keys-randomness-2.en.svg)

KDF context separation avoids treating keys for different purposes as the same key.

<a id="reading-quote-2"></a>

Uniqueness, unpredictability and entropy are different requirements; the role of the value determines which apply.

> creating a nonce in some protocols needs only uniqueness

[creating a nonce in some protocols needs only…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=The%20%22quality%22%20of%20the%20randomness%20required%20for%20these%20applications%20varies.).


## Each parameter has its own requirement

Keys, nonces, salts and identifiers can look like similar byte blocks while having different requirements. Some need unpredictability, some uniqueness, and some both. Check the specific construction, then consider the lifecycle: storage, access, renewal and destruction. A good randomness source addresses only the beginning of that story.

<a id="reading-figure-3"></a>

![Similar blocks, different requirements](images/keys-randomness-3.en.svg)

A key requires suitable unpredictability, nonce rules come from the selected scheme, and a salt separates records with identical passwords. These are different roles, not permission to apply one generation rule to every byte block.

## A uniform range is not any remainder operation

A uniform distribution gives every permitted outcome the same probability. If the source integer range is not divisible by 6, taking remainder modulo 6 favours some outcomes slightly. randombytes_uniform handles this issue. A CSPRNG, Cryptographically Secure Pseudorandom Number Generator, also provides unpredictability: a uniform-looking histogram alone does not prove the next value cannot be guessed. [libsodium randomness](https://doc.libsodium.org/generating_random_data).

<a id="reading-quote-3"></a>

> The randombytes_uniform() function returns an unpredictable value between 0 and upper_bound (excluded).

[The randombytes\_uniform() function returns an unpredictable value between…](https://doc.libsodium.org/generating_random_data#:~:text=The%20randombytes_uniform%28%29%20function%20returns%20an%20unpredictable%20value%20between%200%20and%20upper_bound%20%28excluded%29.).


<a id="reading-example-keys-randomness-random-buffer"></a>

### Obtain secret material

After successful sodium initialization, key is a writable 32-byte native buffer.

```lmx
random\libsodium\randombytes_buf(key 32)
```

The library fills the buffer with unpredictable bytes. This operation does not require a homemade seed based on time or a process identifier.

Example and operations: [random\\libsodium\\randombytes\_buf](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-496).

<a id="reading-figure-4"></a>

![32 random bytes are not 32 printed characters](images/keys-randomness-4.en.svg)

A binary key has an explicit length and may include zero bytes.

<a id="reading-example-keys-randomness-uniform"></a>

### Choose one of six indices

A uniformly distributed index is needed for a six-element array.

```lmx
random\libsodium\randombytes_uniform(6)
```

Possible values are 0, 1, 2, 3, 4 and 5; 6 is excluded. For a conventional die, the application then adds 1.

Example and operations: [random\\libsodium\\randombytes\_uniform](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-473).

<a id="reading-figure-5"></a>

![Upper bound 6 is excluded](images/keys-randomness-5.en.svg)

All six indices are equally eligible; faces 1–6 need a separate shift.

## HKDF and password KDFs start from different inputs

HKDF derives keys from sufficiently strong key material; context labels separate purposes such as sending and receiving. PBKDF2 starts from a password and deliberately repeats computation to increase guessing cost. A salt is a separate, usually public derivation input; it does not turn a weak password into a random secret key. Select a KDF according to the input’s origin rather than merely the desired output length.

<a id="reading-example-keys-randomness-erase"></a>

### End a secret buffer’s lifetime

key is the same writable 32-byte buffer; this copy is no longer needed.

```lmx
crypto\libsodium\memzero(key 32)
```

The specified region is cleared. Temporary copies and logs do not disappear because of this call; avoid unnecessary copies of secret material.

Example and operations: [crypto\\libsodium\\memzero](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6236).

<a id="reading-figure-6"></a>

![Secret material has a bounded lifetime](images/keys-randomness-6.en.svg)

After clearing, the buffer is not used as the previous key.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Networks and secure communication / Cryptographic mechanisms](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-security) · [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-keys-randomness) · [How random and low-discrepancy sequences explore possible outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-connection-keys-randomness)

<details>
<summary>Back to the full reference (86)</summary>

**base:libsodium — method reference**

- [crypto\_core\_ristretto255\_random](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_e6aa843818e6bbff)
- [crypto\_core\_ristretto255\_scalar\_random](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_f18b096d42366ae8)
- [crypto\_kdf\_hkdf\_sha256\_bytes\_max](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_38d75f164add473a)
- [crypto\_kdf\_hkdf\_sha256\_bytes\_min](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_b8397e7828a74e6b)
- [crypto\_kdf\_hkdf\_sha256\_expand](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_56e834be3ed0327a)
- [crypto\_kdf\_hkdf\_sha256\_extract](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_5b94c12038119255)
- [crypto\_kdf\_hkdf\_sha256\_extract\_final](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_7f65557ae95be84a)
- [crypto\_kdf\_hkdf\_sha256\_extract\_init](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_7b0a63c22483cabc)
- [crypto\_kdf\_hkdf\_sha256\_extract\_update](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_eafab61bc37c5fac)
- [crypto\_kdf\_hkdf\_sha256\_keybytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_9a9c67a15c857a86)
- [crypto\_kdf\_hkdf\_sha256\_keygen](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_431bfc436726991f)
- [crypto\_kdf\_hkdf\_sha256\_statebytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_f1ff2d5696381dc2)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_max](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_060e4e9b4ef52ee0)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_min](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_5f1675d3b5b6b682)
- [crypto\_kdf\_hkdf\_sha512\_expand](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_81291d6bfcce8a79)
- [crypto\_kdf\_hkdf\_sha512\_extract](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_f291b5b86eade9f6)
- [crypto\_kdf\_hkdf\_sha512\_extract\_final](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_9a1a650d1b46a55c)
- [crypto\_kdf\_hkdf\_sha512\_extract\_init](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_47fa46365d384b3f)
- [crypto\_kdf\_hkdf\_sha512\_extract\_update](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_1c17e54670902303)
- [crypto\_kdf\_hkdf\_sha512\_keybytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_e177a372776592ca)
- [crypto\_kdf\_hkdf\_sha512\_keygen](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_d44998fee53d5486)
- [crypto\_kdf\_hkdf\_sha512\_statebytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_06e37249b61f094d)
- [randombytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_7b510d3d3aada5a0)
- [randombytes\_buf](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_74b85365313baa3d)
- [randombytes\_buf\_deterministic](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_fc17fa4684b3cc68)
- [randombytes\_close](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_b7ffeccd4b7a8b99)
- [randombytes\_implementation\_name](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_cb11e2acdde2aa59)
- [randombytes\_random](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_7bc7907883e6a844)
- [randombytes\_seedbytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_f32bb24173b1fc87)
- [randombytes\_set\_implementation](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_f6d31744785b325a)
- [randombytes\_stir](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_48a83c6137a1c246)
- [randombytes\_uniform](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_3e4b0ab1000ae1ad)

**base:mbedtls — method reference**

- [mbedtls\_hkdf](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_9a4c3be5bc28245e)
- [mbedtls\_hkdf\_expand](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_77ca5e4580fcf940)
- [mbedtls\_hkdf\_extract](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_99026d1403eeb74c)
- [mbedtls\_pkcs5\_pbkdf2\_hmac](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_836d1228004f2c9f)
- [mbedtls\_pkcs5\_pbkdf2\_hmac\_ext](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_ec42a76d411adce3)
- [psa\_generate\_random](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_f1c3ad50ee95cf3c)
- [psa\_random\_deplete](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_0aa06343d132812b)
- [psa\_random\_reseed](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_86feaa9e93d6bd2e)
- [psa\_random\_set\_prediction\_resistance](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.md&lang=en#method-capi_07f3fe407b0b91ce)

**systems:monocypher — method reference**

- [crypto\_sha512\_hkdf](../read.html?doc=docs/core_catalog/bindings/help/systems_monocypher.md&lang=en#method-capi_878bb623edff5862)
- [crypto\_sha512\_hkdf\_expand](../read.html?doc=docs/core_catalog/bindings/help/systems_monocypher.md&lang=en#method-capi_69de428f899daf0e)

**Elliptic curves**

- [crypto\_core\_ristretto255\_random](../read.html?doc=html/operators/crypto--elliptic-curves.en.md&lang=en#reading-method-capi_e6aa843818e6bbff)
- [crypto\_core\_ristretto255\_scalar\_random](../read.html?doc=html/operators/crypto--elliptic-curves.en.md&lang=en#reading-method-capi_f18b096d42366ae8)

**Passwords and key derivation**

- [crypto\_kdf\_hkdf\_sha256\_bytes\_max](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_38d75f164add473a)
- [crypto\_kdf\_hkdf\_sha256\_bytes\_min](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_b8397e7828a74e6b)
- [crypto\_kdf\_hkdf\_sha256\_expand](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_56e834be3ed0327a)
- [crypto\_kdf\_hkdf\_sha256\_extract](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_5b94c12038119255)
- [crypto\_kdf\_hkdf\_sha256\_extract\_final](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_7f65557ae95be84a)
- [crypto\_kdf\_hkdf\_sha256\_extract\_init](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_7b0a63c22483cabc)
- [crypto\_kdf\_hkdf\_sha256\_extract\_update](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_eafab61bc37c5fac)
- [crypto\_kdf\_hkdf\_sha256\_keybytes](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_9a9c67a15c857a86)
- [crypto\_kdf\_hkdf\_sha256\_keygen](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_431bfc436726991f)
- [crypto\_kdf\_hkdf\_sha256\_statebytes](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_f1ff2d5696381dc2)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_max](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_060e4e9b4ef52ee0)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_min](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_5f1675d3b5b6b682)
- [crypto\_kdf\_hkdf\_sha512\_expand](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_81291d6bfcce8a79)
- [crypto\_kdf\_hkdf\_sha512\_extract](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_f291b5b86eade9f6)
- [crypto\_kdf\_hkdf\_sha512\_extract\_final](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_9a1a650d1b46a55c)
- [crypto\_kdf\_hkdf\_sha512\_extract\_init](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_47fa46365d384b3f)
- [crypto\_kdf\_hkdf\_sha512\_extract\_update](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_1c17e54670902303)
- [crypto\_kdf\_hkdf\_sha512\_keybytes](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_e177a372776592ca)
- [crypto\_kdf\_hkdf\_sha512\_keygen](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_d44998fee53d5486)
- [crypto\_kdf\_hkdf\_sha512\_statebytes](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_06e37249b61f094d)
- [crypto\_sha512\_hkdf](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_878bb623edff5862)
- [crypto\_sha512\_hkdf\_expand](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_69de428f899daf0e)
- [mbedtls\_hkdf](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_9a4c3be5bc28245e)
- [mbedtls\_hkdf\_expand](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_77ca5e4580fcf940)
- [mbedtls\_hkdf\_extract](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_99026d1403eeb74c)
- [mbedtls\_pkcs5\_pbkdf2\_hmac](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_836d1228004f2c9f)
- [mbedtls\_pkcs5\_pbkdf2\_hmac\_ext](../read.html?doc=html/operators/crypto--passwords.en.md&lang=en#reading-method-capi_ec42a76d411adce3)

**Cryptography**

- [psa\_generate\_random](../read.html?doc=html/operators/crypto.en.md&lang=en#reading-method-capi_f1c3ad50ee95cf3c)
- [psa\_random\_deplete](../read.html?doc=html/operators/crypto.en.md&lang=en#reading-method-capi_0aa06343d132812b)
- [psa\_random\_reseed](../read.html?doc=html/operators/crypto.en.md&lang=en#reading-method-capi_86feaa9e93d6bd2e)
- [psa\_random\_set\_prediction\_resistance](../read.html?doc=html/operators/crypto.en.md&lang=en#reading-method-capi_07f3fe407b0b91ce)

**Random numbers**

- [randombytes](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_7b510d3d3aada5a0)
- [randombytes\_buf](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_74b85365313baa3d)
- [randombytes\_buf\_deterministic](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_fc17fa4684b3cc68)
- [randombytes\_close](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_b7ffeccd4b7a8b99)
- [randombytes\_implementation\_name](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_cb11e2acdde2aa59)
- [randombytes\_random](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_7bc7907883e6a844)
- [randombytes\_seedbytes](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_f32bb24173b1fc87)
- [randombytes\_set\_implementation](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_f6d31744785b325a)
- [randombytes\_stir](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_48a83c6137a1c246)
- [randombytes\_uniform](../read.html?doc=html/operators/random.en.md&lang=en#reading-method-capi_3e4b0ab1000ae1ad)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Cryptographically secure pseudorandom number generator — [with properties that make it suitable for use…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=A%20cryptographically%20secure%20pseudorandom%20number%20generator%20%28CSPRNG%29).

<a id="reading-source-2"></a>

2. Cryptographically secure pseudorandom number generator — [creating a nonce in some protocols needs only…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=The%20%22quality%22%20of%20the%20randomness%20required%20for%20these%20applications%20varies.).

<a id="reading-source-3"></a>

3. libsodium — Generating random data — [The randombytes\_uniform() function returns an unpredictable value between…](https://doc.libsodium.org/generating_random_data#:~:text=The%20randombytes_uniform%28%29%20function%20returns%20an%20unpredictable%20value%20between%200%20and%20upper_bound%20%28excluded%29.).

<details>
<summary>Related materials (16)</summary>

- [LMX adapter: crypto.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26058)
- [LMX adapter: crypto.lm2:26100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26100)
- [C source: monocypher-ed25519.h:106 (monocypher: crypto\_sha512\_hkdf\_expand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-106)
- [C source: monocypher-ed25519.h:109 (monocypher: crypto\_sha512\_hkdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-109)
- [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array)
- [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator)
- [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography)
- [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF)
- [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function)
- [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS)
- [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29)
- [Wikipedia: PBKDF2](https://en.wikipedia.org/wiki/PBKDF2)
- [Repository: monocypher: crypto\_sha512\_hkdf\_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)
- [Repository: monocypher: crypto\_sha512\_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)
- [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)
- [Repository: libsodium](https://github.com/jedisct1/libsodium)

</details>


Wikipedia contributors: [Cryptographically secure pseudorandom number generator — contributors and revision history](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

libsodium contributors: [libsodium — Generating random data](https://doc.libsodium.org/generating_random_data). [Source terms](https://doc.libsodium.org/generating_random_data).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
