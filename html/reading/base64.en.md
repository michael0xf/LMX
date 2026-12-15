<details>
<summary>Related materials (12)</summary>

- [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array)
- [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer)
- [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte)
- [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime)
- [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64)
- [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29)
- [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH)
- [Repository: libsodium](https://github.com/jedisct1/libsodium)
- [Repository: libssh2](https://github.com/libssh2/libssh2)
- [Documentation: libssh2\_base64\_decode](https://libssh2.org/libssh2_base64_decode.html)
- [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
- [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Networks and secure communication / Network transport](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-transport) · [How clients and servers exchange HTTP requests and responses](../read.html?doc=html/reading/http.en.md&lang=en#reading-connection-base64) · [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-base64)

<a id="reading-content"></a>

# How binary data travels through a text-only channel

A text channel must carry a picture. Base64 changes the representation of bytes so transmission can use a limited set of printable characters.

## Three bytes become four characters

Base64 splits the 24 bits of three input bytes into four groups of 6 bits. Each group selects a character from a 64-symbol alphabet. An incomplete final input group follows ending rules, sometimes using padding: trailing `=` characters that mark the incomplete group. Decoding reverses the transformation and recovers the original bytes without loss.

<a id="reading-figure-1"></a>

![24 bits split into six-bit groups](images/base64-1.en.svg)

Grouping changes while the original bits are preserved; padding concerns an incomplete ending.

<a id="reading-quote-1"></a>

The representation changes to fit a text transport while preserving the original byte values.

> a communication channel that only supports text

[a communication channel that only supports text…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).


## Convenience costs extra space

Four text characters usually occupy more space than the three original bytes. Long inputs therefore grow by roughly one third before any surrounding container is counted. This is a compatibility cost for text transport, not compression. Base64 is also not encryption: anyone who knows the format can decode the content without a secret key.

<a id="reading-connection-http"></a>

[HTTP](../read.html?doc=html/reading/http.en.md&lang=en#reading-content) illustrates protocol fields that may need an agreed textual representation of binary values.

<a id="reading-figure-2"></a>

![The text representation returns to the original bytes](images/base64-2.en.svg)

Encoding makes the representation transportable; it does not make the contents secret.

<a id="reading-quote-2"></a>

Text compatibility adds storage overhead rather than compressing the payload or hiding it.

> Base64 encoding increases the size by 33%

[Base64 encoding increases the size by 33%…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).


## Variants must agree

Standard and URL-safe alphabets use different characters for two values. Padding, whitespace and line-break rules also depend on the protocol. A decoder should accept the agreed variant and report invalid input. Decoding still leaves the inner format, size and meaning to validate: successful conversion does not establish that a received file is trustworthy.

<a id="reading-connection-encryption"></a>

Concealment requires [encryption](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-content); Base64 only changes how the original bytes are represented.

<a id="reading-figure-3"></a>

![Two alphabet positions differ](images/base64-3.en.svg)

For values 62 and 63, standard Base64 uses + and /, while the URL-safe variant uses - and _. Encoder and decoder must agree on these mappings; padding and line-break rules are agreed separately.

## Buffer length differs from representation length

Base64 represents each three bytes with four characters. Some C APIs need a terminating NUL, but it is not a Base64 character and is normally not transmitted. Padding, trailing = characters, has another role: marking an incomplete final group. Keep input length, encoded-text length and output capacity separate even in a tiny example. [libsodium helpers](https://doc.libsodium.org/helpers#base64-encodingdecoding).

<a id="reading-quote-3"></a>

> The returned length includes a trailing \0 byte.

[The returned length includes a trailing \\0 byte…](https://doc.libsodium.org/helpers#base64-encodingdecoding).


<a id="reading-example-base64-encoded-size"></a>

### Compute output-buffer size

variant is the native constant sodium_base64_VARIANT_ORIGINAL. The binary input contains the three bytes Man.

```lmx
crypto\libsodium\base64_encoded_len(3 variant)
```

The buffer needs 5 bytes: four Base64 characters and a terminating NUL. This is storage size, not the transmitted string length.

Example and operations: [crypto\\libsodium\\base64\_encoded\_len](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2404).

<a id="reading-figure-4"></a>

![Three bytes need five slots with a string NUL](images/base64-4.en.svg)

The last slot stores NUL and is excluded from text length.

<a id="reading-example-base64-encode"></a>

### Encode Man as TWFu

input contains the three bytes Man; output holds 5 bytes; variant is ORIGINAL.

```lmx
crypto\libsodium\bin2base64(output 5 input 3 variant)
```

After success, the text is TWFu. It is reversible without a secret key: encoding changes representation without concealing data.

Example and operations: [crypto\\libsodium\\bin2base64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2323).

<a id="reading-figure-5"></a>

![Man ↔ TWFu](images/base64-5.en.svg)

This is an exact reversible representation change, not encryption.

## A decoder accepts a chosen alphabet and boundary

Base64url uses a URL-friendly alphabet instead of the usual + and /; padding policy also belongs to the agreement. A decoder needs the variant and permitted-separator rule. Accepting a valid prefix does not always mean consuming the entire input: an API may report where it stopped. For a single-format field, check decoding and any disallowed remainder, then apply constraints to the restored bytes.

<a id="reading-example-base64-decode"></a>

### Obtain original bytes and their length

text contains the four characters TWFu; output holds 3 bytes. ignore is an empty C string; decoded_size and end_out are writable output pointers; variant is ORIGINAL.

```lmx
crypto\libsodium\base642bin(output 3 text 4 ignore decoded_size end_out variant)
```

Check status, decoded_size and the consumed-input end. This example produces the three bytes Man; do not silently accept arbitrary trailing text.

Example and operations: [crypto\\libsodium\\base642bin](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5781).

<a id="reading-figure-6"></a>

![Check both data and the input boundary](images/base64-6.en.svg)

These counts apply to TWFu; for other input obtain them from the API results.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Networks and secure communication / Network transport](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-transport) · [How clients and servers exchange HTTP requests and responses](../read.html?doc=html/reading/http.en.md&lang=en#reading-connection-base64) · [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-base64)

<details>
<summary>Back to the full reference (38)</summary>

**base:libsodium — method reference**

- [sodium\_base642bin](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_c6f8421c3e9b7cc4)
- [sodium\_base64\_encoded\_len](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_877015e106ee25e7)
- [sodium\_bin2base64](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.md&lang=en#method-capi_81e4990d27c77c73)

**platform\_extra:apr — method reference**

- [apr\_decode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_688b34c38afc3349)
- [apr\_decode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_83e08e9cb4cb5d5d)
- [apr\_encode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_c6abc19fc9e0d94b)
- [apr\_encode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_4bddd0d97753e159)
- [apr\_pdecode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_d51f3374bdae55f3)
- [apr\_pdecode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_ce384f583f23f9e5)
- [apr\_pencode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_68b889904b38692e)
- [apr\_pencode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.md&lang=en#method-capi_8403892f34d54a45)

**platform\_extra:apr\_util — method reference**

- [apr\_base64\_decode](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_a9549b41b334e9a4)
- [apr\_base64\_decode\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_998d539a33ca6761)
- [apr\_base64\_decode\_len](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_00006c3595fd9839)
- [apr\_base64\_encode](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_becddb92e2c387dc)
- [apr\_base64\_encode\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_fbd6edc84e2fb2f8)
- [apr\_base64\_encode\_len](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_4995926417c4fdcd)
- [apr\_sha1\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.md&lang=en#method-capi_2aaf8354e842b63b)

**systems:libssh2 — method reference**

- [libssh2\_base64\_decode](../read.html?doc=docs/core_catalog/bindings/help/systems_libssh2.md&lang=en#method-capi_cf3ddf31bace3461)

**Encoding and parsing**

- [sodium\_base642bin](../read.html?doc=html/operators/crypto--encoding.en.md&lang=en#reading-method-capi_c6f8421c3e9b7cc4)
- [sodium\_base64\_encoded\_len](../read.html?doc=html/operators/crypto--encoding.en.md&lang=en#reading-method-capi_877015e106ee25e7)
- [sodium\_bin2base64](../read.html?doc=html/operators/crypto--encoding.en.md&lang=en#reading-method-capi_81e4990d27c77c73)

**Decoding and reading — 1**

- [apr\_base64\_decode\_binary](../read.html?doc=html/operators/document-binary--read-01.en.md&lang=en#reading-method-capi_998d539a33ca6761)
- [apr\_base64\_decode](../read.html?doc=html/operators/document-binary--read-01.en.md&lang=en#reading-method-capi_a9549b41b334e9a4)
- [apr\_base64\_decode\_len](../read.html?doc=html/operators/document-binary--read-01.en.md&lang=en#reading-method-capi_00006c3595fd9839)

**Encoding and writing — 1**

- [apr\_base64\_encode\_binary](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_fbd6edc84e2fb2f8)
- [apr\_decode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_83e08e9cb4cb5d5d)
- [apr\_encode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_4bddd0d97753e159)
- [apr\_pdecode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_ce384f583f23f9e5)
- [apr\_pencode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_8403892f34d54a45)
- [apr\_base64\_encode](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_becddb92e2c387dc)
- [apr\_base64\_encode\_len](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_4995926417c4fdcd)
- [apr\_decode\_base64](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_688b34c38afc3349)
- [apr\_encode\_base64](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_c6abc19fc9e0d94b)
- [apr\_pdecode\_base64](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_d51f3374bdae55f3)
- [apr\_pencode\_base64](../read.html?doc=html/operators/document-binary--write-01.en.md&lang=en#reading-method-capi_68b889904b38692e)

**Hashing**

- [apr\_sha1\_base64](../read.html?doc=html/operators/hash.en.md&lang=en#reading-method-capi_2aaf8354e842b63b)

**SSH connections**

- [libssh2\_base64\_decode](../read.html?doc=html/operators/net-ssh.en.md&lang=en#reading-method-capi_cf3ddf31bace3461)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Base64 — [a communication channel that only supports text…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).

<a id="reading-source-2"></a>

2. Base64 — [Base64 encoding increases the size by 33%…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).

<a id="reading-source-3"></a>

3. libsodium — Base64 encoding/decoding — [The returned length includes a trailing \\0 byte…](https://doc.libsodium.org/helpers#base64-encodingdecoding).

<details>
<summary>Related materials (12)</summary>

- [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array)
- [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer)
- [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte)
- [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime)
- [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64)
- [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29)
- [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH)
- [Repository: libsodium](https://github.com/jedisct1/libsodium)
- [Repository: libssh2](https://github.com/libssh2/libssh2)
- [Documentation: libssh2\_base64\_decode](https://libssh2.org/libssh2_base64_decode.html)
- [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
- [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

</details>


Wikipedia contributors: [Base64 — contributors and revision history](https://en.wikipedia.org/wiki/Base64?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

libsodium contributors: [libsodium — Base64 encoding/decoding](https://doc.libsodium.org/helpers). [Source terms](https://doc.libsodium.org/helpers#base64-encodingdecoding).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
