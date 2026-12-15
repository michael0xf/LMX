<details>
<summary>Связанные материалы (12)</summary>

- [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array)
- [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer)
- [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte)
- [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)
- [Репозиторий: libssh2](https://github.com/libssh2/libssh2)
- [Документация: libssh2\_base64\_decode](https://libssh2.org/libssh2_base64_decode.html)
- [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime)
- [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64)
- [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29)
- [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH)
- [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
- [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

</details>

<a id="reading-navigation-top"></a>

**К разделам занимательного чтения:** [Сети и защищённая связь / Сетевой обмен](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-transport) · [Как HTTP clients и servers обмениваются requests и responses](../read.html?doc=html/reading/http.ru.md&lang=ru#reading-connection-base64) · [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-base64)

<a id="reading-content"></a>

# Как Base64 переносит binary data через текстовый канал

Текстовый канал должен перенести картинку. Base64 меняет способ записи bytes так, чтобы передача обходилась ограниченным набором печатных знаков.

## Три bytes становятся четырьмя знаками

Base64 группирует 24 bits трёх исходных bytes в четыре группы по 6 bits. Каждая выбирает один знак из alphabet из 64 элементов. Если последняя группа входа неполна, применяются правила окончания и иногда padding — завершающие знаки `=`, отмечающие неполную группу. Восстановление обращает это преобразование и возвращает исходные bytes без потери.

<a id="reading-figure-1"></a>

![24 bits делятся на группы по шесть](images/base64-1.ru.svg)

Группировка меняется, но исходные bits сохраняются; padding относится к неполному окончанию.

<a id="reading-quote-1"></a>

> Base64 — binary-to-text encoding, использующий 64 печатных characters для представления каждого 6-bit segment последовательности bytes. Как и другие binary-to-text encodings, Base64 позволяет передавать binary data через communication channel, поддерживающий только текст.

перевод [Base64 — binary-to-text encoding, использующий 64 печатных characters…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).


## Удобство стоит дополнительного места

Четыре текстовых знака обычно занимают больше места, чем три исходных bytes. Поэтому encoding увеличивает объём примерно на треть для длинного входа, ещё до внешней обёртки. Это плата за совместимость с текстовым transport, а не compression. Base64 также не является encryption: любой знающий формат может восстановить содержимое без secret key.

<a id="reading-connection-http"></a>

[HTTP](../read.html?doc=html/reading/http.ru.md&lang=ru#reading-content) показывает текстовые поля protocol, где может понадобиться согласованная запись двоичных значений.

<a id="reading-figure-2"></a>

![Текстовая запись возвращается в исходные bytes](images/base64-2.ru.svg)

Encoding обеспечивает переносимость представления, а не секретность содержимого.

<a id="reading-quote-2"></a>

> По сравнению с исходными данными Base64 encoding увеличивает размер на 33%; при добавлении line breaks для типичной длины строки прибавляется ещё примерно 3%.

перевод [По сравнению с исходными данными Base64 encoding увеличивает…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).


## Варианты должны договориться

Обычный и URL-safe alphabets используют разные знаки для двух значений. Требования к padding, пробелам и переводам строк тоже зависят от protocol. Decoder должен принимать именно согласованный вариант и сообщать о неверном входе. После decode по-прежнему нужны проверки внутреннего формата, размера и смысла данных: успешное преобразование не делает присланный файл достоверным.

<a id="reading-connection-encryption"></a>

Чтобы скрыть содержимое, требуется [encryption](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-content); Base64 только меняет способ записи исходных bytes.

<a id="reading-figure-3"></a>

![Две позиции алфавита различаются](images/base64-3.ru.svg)

Для значений 62 и 63 standard Base64 использует + и /, а URL-safe вариант — - и _. Эти два соответствия должны совпадать у encoder и decoder; padding и переносы строк согласуются отдельно.

## Length buffer и length representation различаются

Base64 представляет каждые 3 bytes четырьмя characters. Завершающий NUL нужен некоторым C APIs для строки, но не является Base64 character и обычно не передаётся вместе с ней. Padding, символы = в конце, имеет другую роль: обозначает неполную последнюю группу. Поэтому три числа — input length, encoded text length и output capacity — записывают отдельно, даже если пример очень маленький. [libsodium helpers](https://doc.libsodium.org/helpers#base64-encodingdecoding).

<a id="reading-quote-3"></a>

> Возвращённая длина включает завершающий byte \0.

перевод [Возвращённая длина включает завершающий byte \\0…](https://doc.libsodium.org/helpers#base64-encodingdecoding).


<a id="reading-example-base64-encoded-size"></a>

### Вычислить размер output buffer

variant — native constant sodium_base64_VARIANT_ORIGINAL. Binary input содержит три bytes Man.

```lmx
crypto\libsodium\base64_encoded_len(3 variant)
```

Требуется 5 bytes: четыре Base64 characters и завершающий NUL. Этот размер предназначен для buffer, а не для длины передаваемой строки.

Пример и операции: [crypto\\libsodium\\base64\_encoded\_len](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9147).

<a id="reading-figure-4"></a>

![Три bytes требуют пяти мест со строковым NUL](images/base64-4.ru.svg)

Последнее место хранит NUL и не входит в text length.

<a id="reading-example-base64-encode"></a>

### Записать Man как TWFu

input содержит три bytes Man; output вмещает 5 bytes; variant — ORIGINAL.

```lmx
crypto\libsodium\bin2base64(output 5 input 3 variant)
```

После успешного вызова text равен TWFu. Он обратим без secret key: encoding меняет представление, но не скрывает данные.

Пример и операции: [crypto\\libsodium\\bin2base64](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9148).

<a id="reading-figure-5"></a>

![Man ↔ TWFu](images/base64-5.ru.svg)

Это точное обратимое преобразование представления, не encryption.

## Decoder принимает выбранный alphabet и выбранные границы

Base64url использует URL-friendly alphabet вместо обычных + и /; наличие padding тоже входит в agreement. Decoder должен знать variant и правило допустимых separators. Приём корректного prefix ещё не всегда означает, что потреблён весь input: useful API может вернуть место остановки. Для поля одного формата приложение проверяет и результат decode, и отсутствие неразрешённого остатка, а затем применяет ограничения к восстановленным bytes.

<a id="reading-example-base64-decode"></a>

### Получить исходные bytes и их длину

text содержит четыре characters TWFu; output вмещает 3 bytes. ignore — пустая C string; decoded_size и end_out — writable output pointers; variant — ORIGINAL.

```lmx
crypto\libsodium\base642bin(output 3 text 4 ignore decoded_size end_out variant)
```

Проверяют status, decoded_size и конец потреблённого input. Для этого примера получаются три bytes Man; произвольный trailing text не принимают молча.

Пример и операции: [crypto\\libsodium\\base642bin](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9146).

<a id="reading-figure-6"></a>

![Проверяются data и граница input](images/base64-6.ru.svg)

Числа относятся к конкретному примеру TWFu; при другом input их получают из результатов API.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Сети и защищённая связь / Сетевой обмен](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-transport) · [Как HTTP clients и servers обмениваются requests и responses](../read.html?doc=html/reading/http.ru.md&lang=ru#reading-connection-base64) · [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-base64)

<details>
<summary>К разделам полной справки (38)</summary>

**base:libsodium — справка по методам**

- [sodium\_base642bin](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_c6f8421c3e9b7cc4)
- [sodium\_base64\_encoded\_len](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_877015e106ee25e7)
- [sodium\_bin2base64](../read.html?doc=docs/core_catalog/bindings/help/base_libsodium.ru.md&lang=ru#method-capi_81e4990d27c77c73)

**platform\_extra:apr — справка по методам**

- [apr\_decode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_688b34c38afc3349)
- [apr\_decode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_83e08e9cb4cb5d5d)
- [apr\_encode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_c6abc19fc9e0d94b)
- [apr\_encode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_4bddd0d97753e159)
- [apr\_pdecode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_d51f3374bdae55f3)
- [apr\_pdecode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_ce384f583f23f9e5)
- [apr\_pencode\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_68b889904b38692e)
- [apr\_pencode\_base64\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr.ru.md&lang=ru#method-capi_8403892f34d54a45)

**platform\_extra:apr\_util — справка по методам**

- [apr\_base64\_decode](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_a9549b41b334e9a4)
- [apr\_base64\_decode\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_998d539a33ca6761)
- [apr\_base64\_decode\_len](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_00006c3595fd9839)
- [apr\_base64\_encode](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_becddb92e2c387dc)
- [apr\_base64\_encode\_binary](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_fbd6edc84e2fb2f8)
- [apr\_base64\_encode\_len](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_4995926417c4fdcd)
- [apr\_sha1\_base64](../read.html?doc=docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md&lang=ru#method-capi_2aaf8354e842b63b)

**systems:libssh2 — справка по методам**

- [libssh2\_base64\_decode](../read.html?doc=docs/core_catalog/bindings/help/systems_libssh2.ru.md&lang=ru#method-capi_cf3ddf31bace3461)

**Кодирование и разбор**

- [sodium\_base642bin](../read.html?doc=html/operators/crypto--encoding.ru.md&lang=ru#reading-method-capi_c6f8421c3e9b7cc4)
- [sodium\_base64\_encoded\_len](../read.html?doc=html/operators/crypto--encoding.ru.md&lang=ru#reading-method-capi_877015e106ee25e7)
- [sodium\_bin2base64](../read.html?doc=html/operators/crypto--encoding.ru.md&lang=ru#reading-method-capi_81e4990d27c77c73)

**Декодирование и чтение — 1**

- [apr\_base64\_decode\_binary](../read.html?doc=html/operators/document-binary--read-01.ru.md&lang=ru#reading-method-capi_998d539a33ca6761)
- [apr\_base64\_decode](../read.html?doc=html/operators/document-binary--read-01.ru.md&lang=ru#reading-method-capi_a9549b41b334e9a4)
- [apr\_base64\_decode\_len](../read.html?doc=html/operators/document-binary--read-01.ru.md&lang=ru#reading-method-capi_00006c3595fd9839)

**Кодирование и запись — 1**

- [apr\_base64\_encode\_binary](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_fbd6edc84e2fb2f8)
- [apr\_decode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_83e08e9cb4cb5d5d)
- [apr\_encode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_4bddd0d97753e159)
- [apr\_pdecode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_ce384f583f23f9e5)
- [apr\_pencode\_base64\_binary](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_8403892f34d54a45)
- [apr\_base64\_encode](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_becddb92e2c387dc)
- [apr\_base64\_encode\_len](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_4995926417c4fdcd)
- [apr\_decode\_base64](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_688b34c38afc3349)
- [apr\_encode\_base64](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_c6abc19fc9e0d94b)
- [apr\_pdecode\_base64](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_d51f3374bdae55f3)
- [apr\_pencode\_base64](../read.html?doc=html/operators/document-binary--write-01.ru.md&lang=ru#reading-method-capi_68b889904b38692e)

**Хеширование**

- [apr\_sha1\_base64](../read.html?doc=html/operators/hash.ru.md&lang=ru#reading-method-capi_2aaf8354e842b63b)

**Защищённые соединения SSH**

- [libssh2\_base64\_decode](../read.html?doc=html/operators/net-ssh.ru.md&lang=ru#reading-method-capi_cf3ddf31bace3461)

</details>

<a id="reading-sources"></a>

Источники, переводы и права

<a id="reading-source-1"></a>

1. Base64 — перевод [Base64 — binary-to-text encoding, использующий 64 печатных characters…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).

<a id="reading-source-2"></a>

2. Base64 — перевод [По сравнению с исходными данными Base64 encoding увеличивает…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).

<a id="reading-source-3"></a>

3. libsodium — Base64 encoding/decoding — перевод [Возвращённая длина включает завершающий byte \\0…](https://doc.libsodium.org/helpers#base64-encodingdecoding).

<details>
<summary>Связанные материалы (12)</summary>

- [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array)
- [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer)
- [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte)
- [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)
- [Репозиторий: libssh2](https://github.com/libssh2/libssh2)
- [Документация: libssh2\_base64\_decode](https://libssh2.org/libssh2_base64_decode.html)
- [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime)
- [Википедия: Base64](https://ru.wikipedia.org/wiki/Base64)
- [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29)
- [Википедия: SSH](https://ru.wikipedia.org/wiki/SSH)
- [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
- [Репозиторий: apr](https://svn.apache.org/repos/asf/apr/apr/)

</details>


Wikipedia contributors: [Base64 — авторы и история изменений](https://en.wikipedia.org/wiki/Base64?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

libsodium contributors: [libsodium — Base64 encoding/decoding](https://doc.libsodium.org/helpers). [Условия источника](https://doc.libsodium.org/helpers#base64-encodingdecoding).

текст, переводы и рисунки этой страницы созданы для проекта LMX и доступны по [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). При распространении указывайте эту страницу, лицензию и собственные изменения.
