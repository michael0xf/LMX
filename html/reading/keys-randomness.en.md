<details>
<summary>Related materials (14)</summary>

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

<details>
<summary>Back to Reading for the Curious (7)</summary>

**index.en.md**

- [Networks and secure communication / Cryptographic mechanisms](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-security)

**encryption.en.md**

- [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-keys-randomness)

**random-sampling.en.md**

- [How random and low-discrepancy sequences explore possible outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-connection-keys-randomness)

**public-key.en.md**

- [How public keys establish shared secrets and verify signatures](../read.html?doc=html/reading/public-key.en.md&lang=en#reading-connection-keys-randomness)

**hash-authentication.en.md**

- [How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en#reading-connection-keys-randomness)

**memory.en.md**

- [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-keys-randomness)

**configuration.en.md**

- [How configuration files stay readable to people and programs](../read.html?doc=html/reading/configuration.en.md&lang=en#reading-connection-keys-randomness)

</details>

<a id="reading-content"></a>

# Where keys come from and why security needs special randomness

Random dots in a picture and a secret key serve different purposes. A picture needs visible variation; a key needs a source intended for cryptographic use. We follow how to obtain the required bytes, separate their purposes and finish using them.

## Choosing a source for its purpose

A PRNG, pseudorandom number generator, computes a sequence from internal state. This is useful in a simulation: saving its seed, the initial value, lets an experiment be repeated. A CSPRNG, cryptographically secure PRNG, provides a contract suitable for cryptographic tasks. Secret keys use the system or library API intended for that purpose.

Entropy here means uncertainty in the input material. Startup time or a short manually chosen sequence does not replace it. In the libsodium example, the library obtains data from a suitable platform source; the application selects the right call and checks initialisation. See [generating random data](https://doc.libsodium.org/generating_random_data).

<a id="reading-connection-encryption"></a>

An [encryption API](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-content), a library’s encryption functions, defines the key and nonce, a parameter for a particular encryption operation, with their separate lengths and lifetimes.

<a id="reading-connection-random-sampling"></a>

[Random sampling](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-content), selecting observations or values at random, shows why a reproducible simulation generator and a secret-key source serve different purposes.

<a id="reading-connection-public-key"></a>

For a [public-key pair](../read.html?doc=html/reading/public-key.en.md&lang=en#reading-content), a related public and private key, the initial seed can reproduce the same pair and is therefore kept secret.

<a id="reading-figure-1"></a>

![A secret key starts with a suitable source](images/keys-randomness-1.en.svg)

This shows the source’s role; the concrete API defines seeding and CSPRNG guarantees.

<a id="reading-quote-1"></a>

Cryptographic use imposes a stronger contract than merely producing values that appear statistically varied.

> with properties that make it suitable for use in cryptography

[with properties that make it suitable for use…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=A%20cryptographically%20secure%20pseudorandom%20number%20generator%20%28CSPRNG%29).

A [simulation](random-sampling.en.md#reading-content) has a different goal. A researcher rerunning an experiment with the same initial conditions often wants the same sequence.


## Deriving separate keys for separate purposes

A KDF, key derivation function, obtains keys from input material under defined rules. A master key, the source secret, can supply several subkeys, derived keys. A context is a purpose label distinguishing, for example, sending data from storing a file. Purpose becomes part of the function’s input.

HKDF is one standardised derivation method for key material. A password KDF starts with another kind of input, a password. A salt is a separate, usually public derivation input stored alongside the record’s parameters. These concepts help interpret the passage below: a value’s role determines its requirements. See [key-derivation purposes](https://doc.libsodium.org/key_derivation).

<a id="reading-connection-hash-authentication"></a>

For a [MAC](../read.html?doc=html/reading/hash-authentication.en.md&lang=en#reading-content), a shared-secret message check, keep the key’s purpose and selected verification function together so both sides perform the same operation.

<a id="reading-connection-configuration"></a>

Derivation parameters belong to [configuration](../read.html?doc=html/reading/configuration.en.md&lang=en#reading-content), validated settings with defined purposes.

<a id="reading-figure-2"></a>

![Different purposes receive different keys](images/keys-randomness-2.en.svg)

KDF context separation avoids treating keys for different purposes as the same key.

<a id="reading-quote-2"></a>

Uniqueness, unpredictability and entropy are different requirements; the role of the value determines which apply.

> creating a nonce in some protocols needs only uniqueness

[creating a nonce in some protocols needs only…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=The%20%22quality%22%20of%20the%20randomness%20required%20for%20these%20applications%20varies.).

This requirement applies to a particular field and protocol. Other fields, including secret keys, have their own requirements.


<a id="reading-quote-4"></a>

> Multiple secret subkeys can be derived from a single master key.

[Multiple…](https://doc.libsodium.org/key_derivation#deriving-keys-from-a-single-high-entropy-key).


## Equal length does not mean equal role

A key holds the secret for a selected operation. A nonce is an additional parameter for one use of a construction; its API defines how to prepare it. A salt separates derivation records, while an identifier names an object or event. These byte blocks may look alike but have different contracts.

Before filling a buffer, a memory area, the application records the role, length, reuse rules and secrecy requirement. It then defines the lifecycle: who reads the data, when it is replaced and when it is no longer needed. A suitable generator is only one step in that process.

<a id="reading-figure-3"></a>

![Similar blocks, different requirements](images/keys-randomness-3.en.svg)

A key requires suitable unpredictability, nonce rules come from the selected scheme, and a salt separates records with identical passwords. These are different roles, not permission to apply one generation rule to every byte block.

## Choosing one of six outcomes

A uniform distribution gives every permitted outcome equal probability. A six-element array needs indices `0` through `5`. `randombytes_uniform(6)` directly expresses that requirement; adding one turns the index into a die face from `1` through `6`.

This is clearer than a custom transformation of a large random integer: the API defines both bounds and uniform selection. Its upper bound is excluded. Filling a secret key uses a different call, `randombytes_buf`, receiving a buffer and its exact length.

<a id="reading-quote-3"></a>

> The randombytes_uniform() function returns an unpredictable value between 0 and upper_bound (excluded).

[The randombytes\_uniform() function returns an unpredictable value between…](https://doc.libsodium.org/generating_random_data#:~:text=The%20randombytes_uniform%28%29%20function%20returns%20an%20unpredictable%20value%20between%200%20and%20upper_bound%20%28excluded%29.).


<a id="reading-example-keys-randomness-random-buffer"></a>

### Obtain secret material

After successful libsodium initialisation, allocate a 32-byte `key`. `randombytes_buf` receives its address and exact length.

```lmx
crypto.libsodium\init()
key :[32]uchar
random.libsodium\randombytes_buf(@key[0] 32)
```

The library fills the region from its designated source. This call does not need a homemade seed from time or a process number.

<a id="reading-figure-4"></a>

![32 random bytes are not 32 printed characters](images/keys-randomness-4.en.svg)

A binary key has an explicit length and may include zero bytes.

<a id="reading-example-keys-randomness-uniform"></a>

### Picture index and number on the die

After library initialisation, choose an index for six elements. The upper bound `6` in `randombytes_uniform` is excluded.

```lmx
index :uint32_t random.libsodium\randombytes_uniform(6)
face :uint32_t (index + 1)
```

Check the endpoints. With `index = 0` the die shows 1. With `index = 5` it shows 6. If we store all six pictures in an [array](../read.html?doc=html/reading/arrays-lists.en.md&lang=en#reading-content), we can select the picture using `index` and show the player the number `face`.

<a id="reading-figure-5"></a>

![Upper bound 6 is excluded](images/keys-randomness-5.en.svg)

All six indices are equally eligible; faces 1–6 need a separate shift.

## Keeping parameters and clearing unneeded copies

Reproducible derivation needs agreed parameters: the KDF scheme, salt, context and output size. A password KDF also uses the library’s specified work and memory parameters. PBKDF2 and HKDF start from different assumptions and are not interchangeable merely because output lengths match.

Once a particular key copy is no longer needed, clear it with the library’s intended operation. That call knows only the specified region; temporary copies and logs live separately. Avoid unnecessary copies of secret material. A cleared buffer is no longer used as the previous key.

<a id="reading-connection-memory"></a>

[Memory ownership](../read.html?doc=html/reading/memory.en.md&lang=en#reading-content) defines responsibility for keeping and releasing memory: who is responsible for each copy and when it is no longer needed.

<a id="reading-example-keys-randomness-erase"></a>

### End a secret buffer’s lifetime

The teaching values identify one writable 32-byte buffer. `memzero` then clears precisely that region when its former contents are no longer needed.

```lmx
key :[32]uchar
i :uint 0
while: i < 32
    key[i] := i
    i += 1
crypto.libsodium\memzero(@key[0] 32)
```

Clearing does not search for other copies. Manage their lifetimes separately; after the call this buffer no longer represents its former key.

<a id="reading-figure-6"></a>

![Secret material has a bounded lifetime](images/keys-randomness-6.en.svg)

After clearing, the buffer is not used as the previous key.

<a id="reading-navigation-bottom"></a>

<details>
<summary>Back to Reading for the Curious (7)</summary>

**index.en.md**

- [Networks and secure communication / Cryptographic mechanisms](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-security)

**encryption.en.md**

- [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-keys-randomness)

**random-sampling.en.md**

- [How random and low-discrepancy sequences explore possible outcomes](../read.html?doc=html/reading/random-sampling.en.md&lang=en#reading-connection-keys-randomness)

**public-key.en.md**

- [How public keys establish shared secrets and verify signatures](../read.html?doc=html/reading/public-key.en.md&lang=en#reading-connection-keys-randomness)

**hash-authentication.en.md**

- [How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en#reading-connection-keys-randomness)

**memory.en.md**

- [How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en#reading-connection-keys-randomness)

**configuration.en.md**

- [How configuration files stay readable to people and programs](../read.html?doc=html/reading/configuration.en.md&lang=en#reading-connection-keys-randomness)

</details>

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

<a id="reading-source-4"></a>

4. libsodium — Key derivation — [Multiple…](https://doc.libsodium.org/key_derivation#deriving-keys-from-a-single-high-entropy-key).

<details>
<summary>Related materials (14)</summary>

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

libsodium contributors: [libsodium — Key derivation](https://doc.libsodium.org/key_derivation). [Source terms](https://doc.libsodium.org/key_derivation).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
