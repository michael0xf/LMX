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

**Back to Reading for the Curious:** [Networks and secure communication / Network transport](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-transport) · [How clients and servers exchange HTTP requests and responses](../read.html?doc=html/reading/http.en.md&lang=en#reading-connection-base64) · [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-base64) · [How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en#reading-connection-base64) · [What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en#reading-connection-base64) · [How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en#reading-connection-base64)

<a id="reading-content"></a>

# How binary data travels through a text-only channel

A text channel needs to carry a picture or another byte sequence. Base64 is an encoding, a reversible change of representation, that expresses the bytes through a limited set of printable characters. The recipient converts those characters back into the original bytes.

## From bytes to printable characters

A byte contains eight bits, binary digits. Three bytes supply 24 bits; Base64 divides them into four groups of six. Each group selects a character from an alphabet, an agreed set of 64 characters. For example, the text bytes `Man` become `TWFu`.

The encoder writes this representation; the decoder recovers the data. An incomplete final group uses the variant’s ending rules, sometimes including padding, trailing `=` characters. The transformation is exact: decoding returns the same bytes whether they originally represented text or an image.

<a id="reading-figure-1"></a>

![24 bits split into six-bit groups](images/base64-1.en.svg)

Grouping changes while the original bits are preserved; padding concerns an incomplete ending.

<a id="reading-quote-1"></a>

When is this encoding useful?

> a communication channel that only supports text

[a communication channel that only supports text…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).

A small [image](../read.html?doc=html/reading/pixels.en.md&lang=en#reading-content) may have zero bytes near the start. A [JSON](../read.html?doc=html/reading/json.en.md&lang=en#reading-content) text field can carry a Base64 representation. The reader decodes the string before handing the recovered bytes to the image loader.


## Why the result is longer

Four printable characters usually occupy four bytes instead of the original three. Long inputs therefore need roughly one-third extra space before counting any outer wrapper. Padding is more significant for short inputs, so a one- or two-byte example need not grow by exactly 33%.

This is the price of compatibility with a text transport, a transmission mechanism. Compression shortens a representation, encryption protects content using a key, and Base64 changes its alphabet. Knowing the format suffices to reverse it; no secret key is involved.

<a id="reading-connection-http"></a>

[HTTP](../read.html?doc=html/reading/http.en.md&lang=en#reading-content), a request-and-response protocol, has fields that may need an agreed textual representation of binary values.

<a id="reading-connection-encryption"></a>

[Encryption](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-content), a keyed transformation concealing contents, keeps data private; Base64 carries the already selected bytes as text.

<a id="reading-figure-2"></a>

![The text representation returns to the original bytes](images/base64-2.en.svg)

Encoding makes the representation transportable; it does not make the contents secret.

<a id="reading-quote-2"></a>

Text compatibility adds storage overhead rather than compressing the payload or hiding it.

> Base64 encoding increases the size by 33%

[Base64 encoding increases the size by 33%…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).

This approximation is useful for long messages. Three bytes yield four characters. One input byte also produces four characters with padding, two of them `=`.


<a id="reading-example-measure-base64"></a>

### How many characters encode five bytes?

Use padded Base64. Each input group of three bytes, even an incomplete final group, produces four characters.

```lmx
bytes :int 5
groups :int (bytes + 2) / 3
return: groups * 4
```

The word `Hello` occupies five bytes. Integer division `(5 + 2) / 3` gives two groups and the output takes eight characters.

Full example: [reading\_measurements.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_measurements.lm2&lang=en#line-46).

<a id="reading-figure-7"></a>

![Hello in Base64](images/base64-7.en.svg)

The first four characters encode `Hel`. The last four encode `lo` with `=` as padding.

## Choosing a compatible variant

Standard Base64 uses `+` and `/` for the alphabet’s last two values. Base64url replaces them with `-` and `_`, which are convenient in URLs, web-resource addresses. The diagram shows that difference. Padding, permitted spaces and line breaks are agreed separately.

Encoder and decoder therefore select the same variant. The decoder checks its rules rather than accepting any similar-looking text. [Standard Base64](https://www.rfc-editor.org/rfc/rfc4648.html#section-4) and [base64url](https://www.rfc-editor.org/rfc/rfc4648.html#section-5) are specified separately.

<a id="reading-connection-binary-messages"></a>

After decoding, the [binary format](../read.html?doc=html/reading/binary-messages.en.md&lang=en#reading-content), rules for representing fields as bytes, specifies how recovered data forms a record.

<a id="reading-figure-3"></a>

![Two alphabet positions differ](images/base64-3.en.svg)

For values 62 and 63, standard Base64 uses + and /, while the URL-safe variant uses - and _. Encoder and decoder must agree on these mappings; padding and line-break rules are agreed separately.

## Three lengths for one small string

In the example, `Man` occupies three input bytes. Its Base64 text, `TWFu`, occupies four. The libsodium C API additionally writes NUL, a zero byte marking the string’s end, so the output buffer needs five bytes. NUL is not a Base64 character and is different from padding `=`.

Capacity, the buffer’s available space, and actual text length follow different rules. For another input size, `base64_encoded_len` calculates the required storage. Use its result to allocate memory, not automatically as the length of the transmitted text. See [libsodium sizes](https://doc.libsodium.org/helpers#base64-encodingdecoding).

<a id="reading-connection-portable-c"></a>

A [C string](../read.html?doc=html/reading/portable-c.en.md&lang=en#reading-content) marks text’s end with a zero byte; it belongs to string storage rather than Base64 contents.

<a id="reading-quote-3"></a>

> The returned length includes a trailing \0 byte.

[The returned length includes a trailing \\0 byte…](https://doc.libsodium.org/helpers#base64-encodingdecoding).


<a id="reading-example-base64-encoded-size"></a>

### Compute output-buffer size

`3` is the byte length of `Man`; `1` selects `sodium_base64_VARIANT_ORIGINAL`, standard Base64 in this API.

```lmx
input :[]uchar [77 97 110]
crypto.libsodium\base64_encoded_len(3 1)
```

The three bytes of `Man` give four characters, `TWFu`. In a [C string](../read.html?doc=html/reading/portable-c.en.md&lang=en#reading-content) these occupy positions 0 to 3 and the final NUL takes one more place. That is why the function returns 5. Sending just four characters suffices if the recipient already knows the text length.

<a id="reading-figure-4"></a>

![Three bytes need five slots with a string NUL](images/base64-4.en.svg)

The last slot stores NUL and is excluded from text length.

<a id="reading-example-base64-encode"></a>

### Encode Man as TWFu

`input` contains `Man`. `output` has five bytes from the previous calculation; the variant is again `1`.

```lmx
input :[]uchar [77 97 110]
output :[5]char
crypto.libsodium\bin2base64(@output[0] 5 @input[0] 3 1)
```

The result is `TWFu` with a terminating NUL in memory. The data can be recovered without a key: representation changed, not access to its contents.

<a id="reading-figure-5"></a>

![Man ↔ TWFu](images/base64-5.en.svg)

This is an exact reversible representation change, not encryption.

## After decoding, the content still needs checking

On decoding, check status, the recovered byte count and where input consumption stopped. A valid prefix, an initial portion of text, does not necessarily mean the entire input is permitted. If a field must contain only Base64, an unexpected remainder must not be silently discarded.

Then validate the inner format: whether it is the intended image, record or message and whether its size is acceptable. Base64 concerns only representation conversion. The example decodes to `Man`; a real image then needs its parser, the component that reads the image format’s structure.

<a id="reading-connection-patterns-parsing"></a>

[Whole-input validation](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en#reading-content), checking all input, does not stop at an allowed beginning: the remainder also belongs to the field being checked.

<a id="reading-example-base64-decode"></a>

### Obtain original bytes and their length

`textBytes` contains the four characters `TWFu`; `output` holds three bytes. Empty `ignore` permits no additional characters to be skipped.

```lmx
textBytes :[]char "TWFu"
output :[3]uchar
decoded :size_t 0
endOut :@char
crypto.libsodium\base642bin(@output[0] 3 @textBytes[0] 4 "" @decoded @endOut 1)
```

Check the result, `decoded` and `endOut`, the point where input reading stopped. Expect the three bytes `Man` and complete input consumption.

<a id="reading-figure-6"></a>

![Check both data and the input boundary](images/base64-6.en.svg)

These counts apply to TWFu; for other input obtain them from the API results.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Networks and secure communication / Network transport](../read.html?doc=html/reading/index.en.md&lang=en#reading-networks-transport) · [How clients and servers exchange HTTP requests and responses](../read.html?doc=html/reading/http.en.md&lang=en#reading-connection-base64) · [How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en#reading-connection-base64) · [How compact binary messages carry records and arrays](../read.html?doc=html/reading/binary-messages.en.md&lang=en#reading-connection-base64) · [What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en#reading-connection-base64) · [How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en#reading-connection-base64)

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
