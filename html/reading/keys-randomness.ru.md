<details>
<summary>Связанные материалы (14)</summary>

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

<details>
<summary>К разделам занимательного чтения (7)</summary>

**index.ru.md**

- [Сети и защищённая связь / Криптографические механизмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-security)

**encryption.ru.md**

- [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-keys-randomness)

**random-sampling.ru.md**

- [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-keys-randomness)

**public-key.ru.md**

- [Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru#reading-connection-keys-randomness)

**hash-authentication.ru.md**

- [Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru#reading-connection-keys-randomness)

**memory.ru.md**

- [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-keys-randomness)

**configuration.ru.md**

- [Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru#reading-connection-keys-randomness)

</details>

<a id="reading-content"></a>

# Как CSPRNG и KDF готовят keys и зачем нужны nonce и salt

Случайные точки на рисунке и secret key, секретный ключ, служат разным задачам. Для рисунка важна видимая случайность, для key — источник, предназначенный для криптографического использования. Проследим, как получить нужные bytes, разделить их назначения и закончить работу с ними.

## Выбрать источник по назначению

PRNG, pseudorandom number generator, вычисляет последовательность из внутреннего состояния. В simulation, моделировании, это удобно: сохранённый seed, начальное значение, позволяет повторить эксперимент. CSPRNG, cryptographically secure PRNG, — источник с договором, подходящим для криптографических задач. Для secret keys используют именно предназначенный для них системный или библиотечный API.

Entropy здесь означает неопределённость исходного материала. Её не заменяют временем запуска или короткой выбранной вручную последовательностью. В примере libsodium сама обращается к подходящему источнику платформы; приложению нужно выбрать правильный вызов и проверить инициализацию. [Generating random data](https://doc.libsodium.org/generating_random_data).

<a id="reading-connection-encryption"></a>

[Encryption API](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-content), функции шифрования library, задаёт отдельно key и nonce, параметр конкретного шифрования, вместе с их длинами и сроками использования.

<a id="reading-connection-random-sampling"></a>

[Random sampling](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-content), случайный выбор наблюдений или значений, показывает, почему воспроизводимый simulation generator и источник secret keys решают разные задачи.

<a id="reading-connection-public-key"></a>

У [public-key pair](../read.html?doc=html/reading/public-key.ru.md&lang=ru#reading-content), связанных открытого и секретного ключей, исходный seed может воспроизвести ту же пару и потому хранится как секрет.

<a id="reading-figure-1"></a>

![Secret key начинается с подходящего источника](images/keys-randomness-1.ru.svg)

Схема показывает назначение источника; конкретный API определяет seeding и гарантии CSPRNG.

<a id="reading-quote-1"></a>

> Cryptographically secure pseudorandom number generator, CSPRNG, или cryptographic pseudorandom number generator, CPRNG, — PRNG со свойствами, подходящими для cryptography. Его также называют cryptographic random number generator, CRNG.

перевод [Cryptographically secure pseudorandom number generator, CSPRNG, или cryptographic…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=A%20cryptographically%20secure%20pseudorandom%20number%20generator%20%28CSPRNG%29).


## Как получить свой ключ для каждой задачи

KDF, key derivation function, получает keys из исходного материала по заданным правилам. Master key — исходный секрет — может служить основой для нескольких subkeys, производных ключей. Context, метка назначения, различает, например, отправку данных и хранение файла. Так назначение становится частью входа функции.

HKDF — один из стандартизованных способов derivation из ключевого материала. Password KDF работает с другим видом входа, password, паролем. Salt — отдельное, обычно открытое значение derivation — хранится рядом с параметрами записи. Эти понятия помогают читать цитату ниже: требование к значению определяется его ролью. [Назначения key derivation](https://doc.libsodium.org/key_derivation). Упомянутый в цитате one-time pad использует отдельный одноразовый ключевой материал на всё сообщение; это самостоятельная схема со своим договором.

<a id="reading-connection-hash-authentication"></a>

Для [MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru#reading-content), проверки сообщения с общим секретом, назначение key и выбранную функцию проверки сохраняют вместе, чтобы стороны выполняли одну операцию.

<a id="reading-connection-configuration"></a>

Параметры derivation становятся частью [configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru#reading-content), проверяемых настроек с определённым назначением.

<a id="reading-figure-2"></a>

![Разные назначения получают разные keys](images/keys-randomness-2.ru.svg)

Context separation в KDF не позволяет случайно считать ключи разных назначений одним и тем же ключом.

<a id="reading-quote-2"></a>

> Требуемое «качество» randomness зависит от применения. Например, nonce в некоторых protocols требует только uniqueness. Создание master key требует более высокого качества, например большей entropy. В случае one-time pad information-theoretic guarantee совершенной secrecy действует лишь тогда, когда key material приходит из настоящего random source с высокой entropy; произвольного PRNG недостаточно.

перевод [Требуемое «качество» randomness зависит от применения. Например, nonce…](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator#:~:text=The%20%22quality%22%20of%20the%20randomness%20required%20for%20these%20applications%20varies.).


<a id="reading-quote-4"></a>

> Несколько secret subkeys можно получить из одного master key.

перевод [Несколько…](https://doc.libsodium.org/key_derivation#deriving-keys-from-a-single-high-entropy-key).


## Одинаковая длина не означает одинаковую роль

Key хранит секрет для выбранной операции. Nonce — дополнительный параметр отдельного применения схемы; требования к его подготовке задаёт конкретный API. Salt разделяет записи при derivation, а identifier просто называет объект или событие. Эти блоки могут выглядеть одинаково, но у каждого собственный договор.

Перед заполнением buffer, области памяти, приложение фиксирует роль, длину, правила повторного использования и необходимость секретности. Затем определяет lifecycle: кто читает данные, когда они заменяются и когда перестают быть нужны. Хорошая функция генерации — только один шаг этого порядка.

<a id="reading-figure-3"></a>

![Похожие blocks, разные требования](images/keys-randomness-3.ru.svg)

Key требует подходящей непредсказуемости, требования к nonce определяет выбранная схема, а salt разделяет записи с одинаковыми passwords. Это карта разных назначений, а не разрешение применять одно правило генерации ко всем блокам bytes.

## Выбрать один из шести вариантов

Uniform distribution означает одинаковую вероятность каждого допустимого результата. Для array из шести элементов нужны indices от `0` до `5`. Вызов `randombytes_uniform(6)` сразу выражает именно это требование, а прибавление единицы превращает index в число `1..6` для игрального кубика.

Это удобнее самодельного преобразования большого random integer: API уже определяет границы и равномерный выбор. Upper bound, верхняя граница, в этом вызове исключена. Для заполнения secret key используется другой вызов, `randombytes_buf`, который получает buffer и его точную длину.

<a id="reading-quote-3"></a>

> randombytes_uniform() возвращает непредсказуемое значение от 0 до upper_bound, исключая верхнюю границу.

перевод [randombytes\_uniform() возвращает непредсказуемое значение от 0 до upper\_bound…](https://doc.libsodium.org/generating_random_data#:~:text=The%20randombytes_uniform%28%29%20function%20returns%20an%20unpredictable%20value%20between%200%20and%20upper_bound%20%28excluded%29.).


<a id="reading-example-keys-randomness-random-buffer"></a>

### Заполнить буфер случайными байтами

После успешной инициализации libsodium выделяется `key` на 32 bytes. `randombytes_buf` получает его адрес и точную длину.

```lmx
crypto.libsodium\init()
key :[32]uchar
random.libsodium\randombytes_buf(@key[0] 32)
```

Library заполняет область данными из предусмотренного источника. Собственный seed из времени или номера процесса для этого вызова не нужен.

<a id="reading-figure-4"></a>

![32 random bytes — не 32 печатных символа](images/keys-randomness-4.ru.svg)

Binary key хранится с явной длиной и может содержать zero bytes.

<a id="reading-example-keys-randomness-uniform"></a>

### Индекс картинки и число на кубике

После инициализации library выбирается index для шести элементов. Верхняя граница `6` в `randombytes_uniform` не входит в результат.

```lmx
index :uint32_t random.libsodium\randombytes_uniform(6)
face :uint32_t (index + 1)
```

Проверим крайние случаи. При `index = 0` на кубике выпадает 1, при `index = 5` выпадает 6. Если рисунки всех граней сохранены в [массиве](../read.html?doc=html/reading/arrays-lists.ru.md&lang=ru#reading-content), выбирать картинку удобно по `index`, а показывать игроку число `face`.

<a id="reading-figure-5"></a>

![Upper bound 6 исключён](images/keys-randomness-5.ru.svg)

Все шесть indices равноправны; для faces 1–6 нужен отдельный сдвиг.

## Какие параметры сохранить и какие копии стереть

Для воспроизводимого derivation нужны согласованные параметры: схема KDF, salt, context и размер результата. Для password KDF дополнительно выбирают предусмотренные library параметры работы и памяти. PBKDF2 и HKDF начинают с разных условий и не заменяют друг друга по совпадению длины output.

Когда конкретная copy key больше не нужна, её очищают предназначенной операцией library. Такой вызов знает только указанную область; временные copies и logs, записи журналов, живут отдельно. Поэтому секретный материал стараются не копировать без необходимости. Очищенный buffer уже не используют как прежний key.

<a id="reading-connection-memory"></a>

[Memory ownership](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-content) определяет ответственность за сохранение и освобождение памяти: кто отвечает за каждую copy и когда она больше не нужна.

<a id="reading-example-keys-randomness-erase"></a>

### Очистить буфер с секретными данными

Учебное заполнение отмечает конкретный writable buffer на 32 bytes. Затем `memzero` очищает именно эту область, когда её прежнее содержимое больше не нужно.

```lmx
key :[32]uchar
i :uint 0
while: i < 32
    key[i] := i
    i += 1
crypto.libsodium\memzero(@key[0] 32)
```

Очистка не ищет другие copies. Их срок жизни определяют отдельно; после вызова этот buffer не представляет прежний key.

<a id="reading-figure-6"></a>

![Secret material имеет ограниченный lifetime](images/keys-randomness-6.ru.svg)

После очистки buffer не используется как прежний key.

<a id="reading-navigation-bottom"></a>

<details>
<summary>К разделам занимательного чтения (7)</summary>

**index.ru.md**

- [Сети и защищённая связь / Криптографические механизмы](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-security)

**encryption.ru.md**

- [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-keys-randomness)

**random-sampling.ru.md**

- [Как PRNG и low-discrepancy sequences исследуют множество вариантов](../read.html?doc=html/reading/random-sampling.ru.md&lang=ru#reading-connection-keys-randomness)

**public-key.ru.md**

- [Как public-key cryptography получает shared secret и проверяет signature](../read.html?doc=html/reading/public-key.ru.md&lang=ru#reading-connection-keys-randomness)

**hash-authentication.ru.md**

- [Чем cryptographic hash отличается от MAC](../read.html?doc=html/reading/hash-authentication.ru.md&lang=ru#reading-connection-keys-randomness)

**memory.ru.md**

- [Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru#reading-connection-keys-randomness)

**configuration.ru.md**

- [Как INI, TOML и YAML задают configuration](../read.html?doc=html/reading/configuration.ru.md&lang=ru#reading-connection-keys-randomness)

</details>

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

<a id="reading-source-4"></a>

4. libsodium — Key derivation — перевод [Несколько…](https://doc.libsodium.org/key_derivation#deriving-keys-from-a-single-high-entropy-key).

<details>
<summary>Связанные материалы (14)</summary>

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

libsodium contributors: [libsodium — Key derivation](https://doc.libsodium.org/key_derivation). [Условия источника](https://doc.libsodium.org/key_derivation).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
