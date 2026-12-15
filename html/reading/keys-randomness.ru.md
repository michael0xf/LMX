<details>
<summary>Связанные материалы (16)</summary>

- [LMX adapter: crypto.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26058)
- [LMX adapter: crypto.lm2:26100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26100)
- [Исходник C: monocypher-ed25519.h:106 (monocypher: crypto\_sha512\_hkdf\_expand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-106)
- [Исходник C: monocypher-ed25519.h:109 (monocypher: crypto\_sha512\_hkdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-109)
- [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array)
- [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF)
- [Репозиторий: monocypher: crypto\_sha512\_hkdf\_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)
- [Репозиторий: monocypher: crypto\_sha512\_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)
- [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)
- [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)
- [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB)
- [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F)
- [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0)
- [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS)
- [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29)
- [Википедия: PBKDF2](https://ru.wikipedia.org/wiki/PBKDF2)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Сети и защищённая связь / Криптографические механизмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-security) · [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-keys-randomness) · [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-keys-randomness)

<a id="reading-content"></a>

# Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt

Случайные точки на картинке и secret key предъявляют разные требования. Красивое распределение ещё не означает, что следующий результат нельзя предсказать.

## Непредсказуемость важнее внешнего вида

PRNG (pseudorandom number generator) вычисляет последовательность похожих на случайные значений из внутреннего состояния. Это удобно для simulation и повторяемых экспериментов. CSPRNG (cryptographically secure PRNG) дополнительно рассчитан на то, чтобы наблюдатель по уже выданным значениям не мог предсказать будущие при соблюдении условий алгоритма и его инициализации. Начальному состоянию нужна достаточная entropy — неопределённость для такого наблюдателя. Для ключей используют подходящий системный источник randomness, а не время запуска или короткий вручную выбранный seed. Проверки распределения чисел не доказывают стойкость к наблюдателю, который пытается восстановить внутреннее состояние.

<a id="reading-connection-encryption"></a>

[Encryption](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-content) — пример, где предсказуемые keys или неверное использование nonce могут разрушить обещания схемы.

<a id="reading-figure-1"></a>

![Secret key начинается с подходящего источника](images/keys-randomness-1.ru.svg)

Схема показывает назначение источника; конкретный API определяет seeding и гарантии CSPRNG.

<a id="reading-quote-1"></a>

> Cryptographically secure pseudorandom number generator, CSPRNG, или cryptographic pseudorandom number generator, CPRNG, — PRNG со свойствами, подходящими для cryptography. Его также называют cryptographic random number generator, CRNG.

перевод [Cryptographically secure pseudorandom number generator, CSPRNG, или cryptographic…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=A%20cryptographically%20secure%20pseudorandom%20number%20generator%20%28CSPRNG%29).


## KDF преобразует исходный материал

Key derivation function (KDF) получает ключи из исходного секрета с заданными параметрами и назначением. HKDF позволяет получать из одного исходного секрета разные ключи, помеченные контекстом использования, а password-based KDF увеличивает стоимость перебора пароля. Salt не обязан быть секретным: он помогает разделять одинаковые пароли между записями. Ни один KDF не превращает известный противнику вход в неизвестный секрет.

<a id="reading-connection-random-sampling"></a>

[Random sampling](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-content) показывает, почему воспроизводимый simulation generator и источник секретных keys решают разные задачи.

<a id="reading-figure-2"></a>

![Разные назначения получают разные keys](images/keys-randomness-2.ru.svg)

Context separation в KDF не позволяет случайно считать ключи разных назначений одним и тем же ключом.

<a id="reading-quote-2"></a>

> Требуемое «качество» randomness зависит от применения. Например, nonce в некоторых protocols требует только uniqueness. Создание master key требует более высокого качества, например большей entropy. В случае one-time pad information-theoretic guarantee совершенной secrecy действует лишь тогда, когда key material приходит из настоящего random source с высокой entropy; произвольного PRNG недостаточно.

перевод [Требуемое «качество» randomness зависит от применения. Например, nonce…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=The%20%22quality%22%20of%20the%20randomness%20required%20for%20these%20applications%20varies.).


## У каждого параметра своё требование

Key, nonce, salt и identifier могут выглядеть как похожие блоки bytes, но требования различаются. Где-то нужна непредсказуемость, где-то уникальность, а где-то оба свойства. Эти условия проверяют по конкретному construction. Затем учитывают lifecycle: хранение, доступ, обновление и уничтожение ключей. Хороший источник randomness решает только начало этой истории.

<a id="reading-figure-3"></a>

![Похожие blocks, разные требования](images/keys-randomness-3.ru.svg)

Key требует подходящей непредсказуемости, требования к nonce определяет выбранная схема, а salt разделяет записи с одинаковыми passwords. Это карта разных назначений, а не разрешение применять одно правило генерации ко всем блокам bytes.

## Uniform range не получается любым remainder

Uniform distribution даёт одинаковую вероятность каждому допустимому результату. Если диапазон исходного random integer не делится на 6, операция remainder по 6 распределяет некоторые результаты чуть чаще. Library operation randombytes_uniform учитывает это условие. CSPRNG, Cryptographically Secure Pseudorandom Number Generator, нужен ещё для непредсказуемости: равномерная картинка результатов сама по себе не доказывает, что следующий value нельзя угадать. [libsodium randomness](https://doc.libsodium.org/generating_random_data).

<a id="reading-quote-3"></a>

> randombytes_uniform() возвращает непредсказуемое значение от 0 до upper_bound, исключая верхнюю границу.

перевод [randombytes\_uniform() возвращает непредсказуемое значение от 0 до upper\_bound…](https://doc.libsodium.org/generating_random_data#:~:text=The%20randombytes_uniform%28%29%20function%20returns%20an%20unpredictable%20value%20between%200%20and%20upper_bound%20%28excluded%29.).


<a id="reading-example-keys-randomness-random-buffer"></a>

### Получить secret material

После успешной sodium initialization key — writable native buffer на 32 bytes.

```lmx
random\libsodium\randombytes_buf(key 32)
```

Library заполняет buffer непредсказуемыми bytes. Вводить собственный seed из времени или номера процесса для этой операции не требуется.

Пример и операции: [random\\libsodium\\randombytes\_buf](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-496).

<a id="reading-figure-4"></a>

![32 random bytes — не 32 печатных символа](images/keys-randomness-4.ru.svg)

Binary key хранится с явной длиной и может содержать zero bytes.

<a id="reading-example-keys-randomness-uniform"></a>

### Выбрать один из шести индексов

Нужен равновероятный index для array из шести элементов.

```lmx
random\libsodium\randombytes_uniform(6)
```

Возможны 0, 1, 2, 3, 4, 5; граница 6 исключена. Для привычной игральной кости application затем прибавляет 1.

Пример и операции: [random\\libsodium\\randombytes\_uniform](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-473).

<a id="reading-figure-5"></a>

![Upper bound 6 исключён](images/keys-randomness-5.ru.svg)

Все шесть indices равноправны; для faces 1–6 нужен отдельный сдвиг.

## HKDF и password KDF начинают с разных inputs

HKDF получает keys из уже достаточно сильного key material; context labels позволяют разделить назначения, например sending и receiving. PBKDF2 работает с password и намеренно повторяет вычисления, повышая цену перебора. Salt — отдельное, обычно открытое значение для такого derivation; он не превращает слабый password в случайный secret key. Поэтому выбор KDF начинается с происхождения input, а не с нужной длины output.

<a id="reading-example-keys-randomness-erase"></a>

### Завершить lifetime secret buffer

key — тот же writable buffer на 32 bytes; эта copy больше не нужна.

```lmx
crypto\libsodium\memzero(key 32)
```

Очищается выбранная область. Временные copies и logs не исчезают от этого вызова; удобнее не создавать лишних copies secret material.

Пример и операции: [crypto\\libsodium\\memzero](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6236).

<a id="reading-figure-6"></a>

![Secret material имеет ограниченный lifetime](images/keys-randomness-6.ru.svg)

После очистки buffer не используется как прежний key.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Сети и защищённая связь / Криптографические механизмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-security) · [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-keys-randomness) · [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-keys-randomness)

<details>
<summary>К разделам полной справки (86)</summary>

**base:libsodium — справка по методам**

- [crypto\_core\_ristretto255\_random](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_e6aa843818e6bbff)
- [crypto\_core\_ristretto255\_scalar\_random](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_f18b096d42366ae8)
- [crypto\_kdf\_hkdf\_sha256\_bytes\_max](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_38d75f164add473a)
- [crypto\_kdf\_hkdf\_sha256\_bytes\_min](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_b8397e7828a74e6b)
- [crypto\_kdf\_hkdf\_sha256\_expand](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_56e834be3ed0327a)
- [crypto\_kdf\_hkdf\_sha256\_extract](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_5b94c12038119255)
- [crypto\_kdf\_hkdf\_sha256\_extract\_final](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_7f65557ae95be84a)
- [crypto\_kdf\_hkdf\_sha256\_extract\_init](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_7b0a63c22483cabc)
- [crypto\_kdf\_hkdf\_sha256\_extract\_update](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_eafab61bc37c5fac)
- [crypto\_kdf\_hkdf\_sha256\_keybytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_9a9c67a15c857a86)
- [crypto\_kdf\_hkdf\_sha256\_keygen](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_431bfc436726991f)
- [crypto\_kdf\_hkdf\_sha256\_statebytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_f1ff2d5696381dc2)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_max](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_060e4e9b4ef52ee0)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_min](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_5f1675d3b5b6b682)
- [crypto\_kdf\_hkdf\_sha512\_expand](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_81291d6bfcce8a79)
- [crypto\_kdf\_hkdf\_sha512\_extract](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_f291b5b86eade9f6)
- [crypto\_kdf\_hkdf\_sha512\_extract\_final](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_9a1a650d1b46a55c)
- [crypto\_kdf\_hkdf\_sha512\_extract\_init](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_47fa46365d384b3f)
- [crypto\_kdf\_hkdf\_sha512\_extract\_update](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_1c17e54670902303)
- [crypto\_kdf\_hkdf\_sha512\_keybytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_e177a372776592ca)
- [crypto\_kdf\_hkdf\_sha512\_keygen](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_d44998fee53d5486)
- [crypto\_kdf\_hkdf\_sha512\_statebytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_06e37249b61f094d)
- [randombytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_7b510d3d3aada5a0)
- [randombytes\_buf](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_74b85365313baa3d)
- [randombytes\_buf\_deterministic](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_fc17fa4684b3cc68)
- [randombytes\_close](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_b7ffeccd4b7a8b99)
- [randombytes\_implementation\_name](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_cb11e2acdde2aa59)
- [randombytes\_random](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_7bc7907883e6a844)
- [randombytes\_seedbytes](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_f32bb24173b1fc87)
- [randombytes\_set\_implementation](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_f6d31744785b325a)
- [randombytes\_stir](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_48a83c6137a1c246)
- [randombytes\_uniform](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_3e4b0ab1000ae1ad)

**base:mbedtls — справка по методам**

- [mbedtls\_hkdf](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_9a4c3be5bc28245e)
- [mbedtls\_hkdf\_expand](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_77ca5e4580fcf940)
- [mbedtls\_hkdf\_extract](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_99026d1403eeb74c)
- [mbedtls\_pkcs5\_pbkdf2\_hmac](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_836d1228004f2c9f)
- [mbedtls\_pkcs5\_pbkdf2\_hmac\_ext](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_ec42a76d411adce3)
- [psa\_generate\_random](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_f1c3ad50ee95cf3c)
- [psa\_random\_deplete](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_0aa06343d132812b)
- [psa\_random\_reseed](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_86feaa9e93d6bd2e)
- [psa\_random\_set\_prediction\_resistance](../read.html?doc=docs/core_catalog/bindings/help/base_mbedtls.ru.md&lang=ru#method-capi_07f3fe407b0b91ce)

**systems:monocypher — справка по методам**

- [crypto\_sha512\_hkdf](../read.html?doc=docs/core_catalog/bindings/help/systems_monocypher.ru.md&lang=ru#method-capi_878bb623edff5862)
- [crypto\_sha512\_hkdf\_expand](../read.html?doc=docs/core_catalog/bindings/help/systems_monocypher.ru.md&lang=ru#method-capi_69de428f899daf0e)

**Эллиптические кривые**

- [crypto\_core\_ristretto255\_random](../read.html?doc=html/operators/crypto--elliptic-curves.ru.md&lang=ru#reading-method-capi_e6aa843818e6bbff)
- [crypto\_core\_ristretto255\_scalar\_random](../read.html?doc=html/operators/crypto--elliptic-curves.ru.md&lang=ru#reading-method-capi_f18b096d42366ae8)

**Пароли и получение ключей**

- [crypto\_kdf\_hkdf\_sha256\_bytes\_max](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_38d75f164add473a)
- [crypto\_kdf\_hkdf\_sha256\_bytes\_min](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_b8397e7828a74e6b)
- [crypto\_kdf\_hkdf\_sha256\_expand](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_56e834be3ed0327a)
- [crypto\_kdf\_hkdf\_sha256\_extract](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_5b94c12038119255)
- [crypto\_kdf\_hkdf\_sha256\_extract\_final](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_7f65557ae95be84a)
- [crypto\_kdf\_hkdf\_sha256\_extract\_init](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_7b0a63c22483cabc)
- [crypto\_kdf\_hkdf\_sha256\_extract\_update](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_eafab61bc37c5fac)
- [crypto\_kdf\_hkdf\_sha256\_keybytes](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_9a9c67a15c857a86)
- [crypto\_kdf\_hkdf\_sha256\_keygen](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_431bfc436726991f)
- [crypto\_kdf\_hkdf\_sha256\_statebytes](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_f1ff2d5696381dc2)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_max](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_060e4e9b4ef52ee0)
- [crypto\_kdf\_hkdf\_sha512\_bytes\_min](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_5f1675d3b5b6b682)
- [crypto\_kdf\_hkdf\_sha512\_expand](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_81291d6bfcce8a79)
- [crypto\_kdf\_hkdf\_sha512\_extract](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_f291b5b86eade9f6)
- [crypto\_kdf\_hkdf\_sha512\_extract\_final](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_9a1a650d1b46a55c)
- [crypto\_kdf\_hkdf\_sha512\_extract\_init](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_47fa46365d384b3f)
- [crypto\_kdf\_hkdf\_sha512\_extract\_update](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_1c17e54670902303)
- [crypto\_kdf\_hkdf\_sha512\_keybytes](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_e177a372776592ca)
- [crypto\_kdf\_hkdf\_sha512\_keygen](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_d44998fee53d5486)
- [crypto\_kdf\_hkdf\_sha512\_statebytes](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_06e37249b61f094d)
- [crypto\_sha512\_hkdf](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_878bb623edff5862)
- [crypto\_sha512\_hkdf\_expand](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_69de428f899daf0e)
- [mbedtls\_hkdf](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_9a4c3be5bc28245e)
- [mbedtls\_hkdf\_expand](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_77ca5e4580fcf940)
- [mbedtls\_hkdf\_extract](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_99026d1403eeb74c)
- [mbedtls\_pkcs5\_pbkdf2\_hmac](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_836d1228004f2c9f)
- [mbedtls\_pkcs5\_pbkdf2\_hmac\_ext](../read.html?doc=html/operators/crypto--passwords.ru.md&lang=ru#reading-method-capi_ec42a76d411adce3)

**Криптография**

- [psa\_generate\_random](../read.html?doc=html/operators/crypto.ru.md&lang=ru#reading-method-capi_f1c3ad50ee95cf3c)
- [psa\_random\_deplete](../read.html?doc=html/operators/crypto.ru.md&lang=ru#reading-method-capi_0aa06343d132812b)
- [psa\_random\_reseed](../read.html?doc=html/operators/crypto.ru.md&lang=ru#reading-method-capi_86feaa9e93d6bd2e)
- [psa\_random\_set\_prediction\_resistance](../read.html?doc=html/operators/crypto.ru.md&lang=ru#reading-method-capi_07f3fe407b0b91ce)

**Случайные числа**

- [randombytes](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_7b510d3d3aada5a0)
- [randombytes\_buf](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_74b85365313baa3d)
- [randombytes\_buf\_deterministic](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_fc17fa4684b3cc68)
- [randombytes\_close](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_b7ffeccd4b7a8b99)
- [randombytes\_implementation\_name](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_cb11e2acdde2aa59)
- [randombytes\_random](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_7bc7907883e6a844)
- [randombytes\_seedbytes](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_f32bb24173b1fc87)
- [randombytes\_set\_implementation](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_f6d31744785b325a)
- [randombytes\_stir](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_48a83c6137a1c246)
- [randombytes\_uniform](../read.html?doc=html/operators/random.ru.md&lang=ru#reading-method-capi_3e4b0ab1000ae1ad)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Cryptographically secure pseudorandom number generator — перевод [Cryptographically secure pseudorandom number generator, CSPRNG, или cryptographic…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=A%20cryptographically%20secure%20pseudorandom%20number%20generator%20%28CSPRNG%29).

<a id="reading-source-2"></a>

2. Cryptographically secure pseudorandom number generator — перевод [Требуемое «качество» randomness зависит от применения. Например, nonce…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=The%20%22quality%22%20of%20the%20randomness%20required%20for%20these%20applications%20varies.).

<a id="reading-source-3"></a>

3. libsodium — Generating random data — перевод [randombytes\_uniform() возвращает непредсказуемое значение от 0 до upper\_bound…](https://doc.libsodium.org/generating_random_data#:~:text=The%20randombytes_uniform%28%29%20function%20returns%20an%20unpredictable%20value%20between%200%20and%20upper_bound%20%28excluded%29.).

<details>
<summary>Связанные материалы (16)</summary>

- [LMX adapter: crypto.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26058)
- [LMX adapter: crypto.lm2:26100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26100)
- [Исходник C: monocypher-ed25519.h:106 (monocypher: crypto\_sha512\_hkdf\_expand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-106)
- [Исходник C: monocypher-ed25519.h:109 (monocypher: crypto\_sha512\_hkdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-109)
- [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array)
- [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF)
- [Репозиторий: monocypher: crypto\_sha512\_hkdf\_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)
- [Репозиторий: monocypher: crypto\_sha512\_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)
- [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)
- [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)
- [Википедия: Криптографически стойкий генератор псевдослучайных чисел](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8_%D1%81%D1%82%D0%BE%D0%B9%D0%BA%D0%B8%D0%B9_%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B0%D1%82%D0%BE%D1%80_%D0%BF%D1%81%D0%B5%D0%B2%D0%B4%D0%BE%D1%81%D0%BB%D1%83%D1%87%D0%B0%D0%B9%D0%BD%D1%8B%D1%85_%D1%87%D0%B8%D1%81%D0%B5%D0%BB)
- [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F)
- [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0)
- [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS)
- [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29)
- [Википедия: PBKDF2](https://ru.wikipedia.org/wiki/PBKDF2)

</details>


Wikipedia contributors: [Cryptographically secure pseudorandom number generator — авторы и история изменений](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

libsodium contributors: [libsodium — Generating random data](https://doc.libsodium.org/generating_random_data). [Условия источника](https://doc.libsodium.org/generating_random_data).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
