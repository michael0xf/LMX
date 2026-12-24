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

**К разделам занимательного чтения:** [Сети и защищённая связь / Сетевой обмен](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-transport) · [Как HTTP clients и servers обмениваются requests и responses](../read.html?doc=html/reading/http.ru.md&lang=ru#reading-connection-base64) · [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-base64) · [Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru#reading-connection-base64) · [Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru#reading-connection-base64) · [Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru#reading-connection-base64)

<a id="reading-content"></a>

# Как Base64 переносит binary data через текстовый канал

Текстовый канал должен перенести картинку или другой набор bytes. Base64 — encoding, обратимое изменение записи данных, — представляет их ограниченным набором печатных знаков. У получателя эти знаки снова превращаются в исходные bytes.

## От байтов к печатным знакам

Byte содержит восемь bits, двоичных разрядов. Три bytes дают 24 bits; Base64 делит их на четыре группы по шесть. Каждая группа выбирает знак из alphabet, согласованного набора 64 знаков. Например, bytes текста `Man` становятся `TWFu`.

Encoder выполняет эту запись, decoder восстанавливает исходные данные. Если последняя группа неполна, используются правила окончания, иногда с padding — завершающими знаками `=`. Это точное преобразование: после обратного пути возвращаются те же bytes, независимо от того, были ли они текстом или изображением.

<a id="reading-figure-1"></a>

![24 bits делятся на группы по шесть](images/base64-1.ru.svg)

Группировка меняется, но исходные bits сохраняются; padding относится к неполному окончанию.

<a id="reading-quote-1"></a>

Какое ограничение канала связи учитывает Base64?

> канал связи, поддерживающий только текст

перевод [канал связи, поддерживающий только текст…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).

У небольшой [картинки](../read.html?doc=html/reading/pixels.ru.md&lang=ru#reading-content) в самом начале могут встретиться нулевые байты. В текстовом поле [JSON](../read.html?doc=html/reading/json.ru.md&lang=ru#reading-content) можно передать её запись в Base64. Получатель декодирует строку и передаст восстановленные байты программе чтения изображения.


## Почему результат длиннее исходника

Четыре печатных знака обычно занимают четыре bytes вместо трёх исходных. Для длинного входа это даёт примерно треть дополнительного места до учёта внешней обёртки. У коротких входов доля padding заметнее, поэтому пример из одного или двух bytes не обязан давать ровно 33%.

Это плата за совместимость с текстовым transport, способом передачи. Compression сокращает представление, encryption закрывает содержимое с помощью key, а Base64 меняет alphabet. Знания формата достаточно для обратного преобразования; секретного key для него нет.

<a id="reading-connection-http"></a>

[HTTP](../read.html?doc=html/reading/http.ru.md&lang=ru#reading-content), protocol запросов и ответов, содержит поля, которым может потребоваться согласованная текстовая запись двоичных значений.

<a id="reading-connection-encryption"></a>

[Encryption](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-content), шифрование с ключом, скрывает содержимое; Base64 позволяет переносить уже выбранные bytes текстом.

<a id="reading-figure-2"></a>

![Текстовая запись возвращается в исходные bytes](images/base64-2.ru.svg)

Encoding обеспечивает переносимость представления, а не секретность содержимого.

<a id="reading-quote-2"></a>

Как меняется объём при переходе от двоичных данных к тексту?

> Кодирование Base64 увеличивает размер на 33 процента

перевод [Кодирование Base64 увеличивает размер на 33 процента…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).

Это приближение удобно для длинных сообщений. Три байта дают четыре знака. Для одного байта с заполнением также нужны четыре знака, два из них — `=`.


<a id="reading-example-measure-base64"></a>

### Сколько знаков займут пять байтов?

Возьмём Base64 с заполнением до полной четвёрки. Каждой тройке входных байтов, даже неполной, соответствуют четыре знака.

```lmx
bytes :int 5
groups :int (bytes + 2) / 3
return: groups * 4
```

У слова `Hello` пять байтов. Целочисленное деление `(5 + 2) / 3` даёт две группы. На выходе восемь знаков.

Полный пример: [reading\_measurements.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_measurements.lm2&lang=ru#line-46).

<a id="reading-figure-7"></a>

![Hello в Base64](images/base64-7.ru.svg)

Первые четыре знака кодируют `Hel`, последние четыре — `lo` с заполнением. Знак `=` занимает свободное место.

## Как выбрать совместимый вариант

Standard Base64 использует `+` и `/` для двух последних значений alphabet. Base64url заменяет их на `-` и `_`, удобные в URL, адресах веб-ресурсов. На рисунке показана именно эта разница. Padding, разрешённые пробелы и line breaks, переводы строк, согласуются отдельно.

Поэтому encoder и decoder выбирают один и тот же variant, вариант формата. Decoder проверяет его правила, а не принимает любой похожий текст. [Standard Base64](https://www.rfc-editor.org/rfc/rfc4648.html#section-4) и [base64url](https://www.rfc-editor.org/rfc/rfc4648.html#section-5) описаны раздельно.

<a id="reading-connection-binary-messages"></a>

После обратного преобразования [binary format](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru#reading-content), правила записи полей в bytes, задаёт, как читать восстановленные данные как запись.

<a id="reading-figure-3"></a>

![Две позиции алфавита различаются](images/base64-3.ru.svg)

Для значений 62 и 63 standard Base64 использует + и /, а URL-safe вариант — - и _. Эти два соответствия должны совпадать у encoder и decoder; padding и переносы строк согласуются отдельно.

## Три длины у одной маленькой строки

В примере `Man` занимает три input bytes. Base64 text `TWFu` занимает четыре. C API libsodium дополнительно записывает NUL, нулевой byte, обозначающий конец строки: output buffer, область памяти под результат, должен вмещать пять bytes. NUL не принадлежит alphabet Base64 и не равен padding `=`.

Capacity — вместимость buffer — и фактическая text length передаются по разным правилам. Для другого размера входа нужное место вычисляет `base64_encoded_len`. Возвращённую вместимость используют для памяти, а не автоматически как длину передаваемого текста. [Размеры в libsodium](https://doc.libsodium.org/helpers#base64-encodingdecoding).

<a id="reading-connection-portable-c"></a>

[C string](../read.html?doc=html/reading/portable-c.ru.md&lang=ru#reading-content) обозначает конец текста нулевым byte; он относится к памяти строки, а не к содержимому Base64.

<a id="reading-quote-3"></a>

> Возвращённая длина включает завершающий byte \0.

перевод [Возвращённая длина включает завершающий byte \\0…](https://doc.libsodium.org/helpers#base64-encodingdecoding).


<a id="reading-example-base64-encoded-size"></a>

### Рассчитать размер буфера для результата

`3` — длина bytes `Man`; `1` обозначает `sodium_base64_VARIANT_ORIGINAL`, standard Base64 в этом API.

```lmx
input :[]uchar [77 97 110]
crypto.libsodium\base64_encoded_len(3 1)
```

Из трёх байтов `Man` получатся четыре знака `TWFu`. В [строке C](../read.html?doc=html/reading/portable-c.ru.md&lang=ru#reading-content) для них нужны позиции с 0 по 3, а для завершающего NUL ещё одна позиция. Поэтому функция вернёт 5. По сети достаточно передать четыре знака, если длина текста уже известна получателю.

<a id="reading-figure-4"></a>

![Три bytes требуют пяти мест со строковым NUL](images/base64-4.ru.svg)

Последнее место хранит NUL и не входит в text length.

<a id="reading-example-base64-encode"></a>

### Как из «Man» получается «TWFu»

`input` содержит `Man`. Для `output` выделены пять bytes согласно предыдущему расчёту; variant снова равен `1`.

```lmx
input :[]uchar [77 97 110]
output :[5]char
crypto.libsodium\bin2base64(@output[0] 5 @input[0] 3 1)
```

Получается текст `TWFu` с завершающим NUL в памяти. Данные можно восстановить без key: изменилось представление, а не доступ к содержимому.

<a id="reading-figure-5"></a>

![Man ↔ TWFu](images/base64-5.ru.svg)

Это точное обратимое преобразование представления, не encryption.

## Что проверить после декодирования

При decode проверяют status, число восстановленных bytes и место остановки чтения. Корректный prefix, начальный фрагмент текста, не обязательно означает, что весь input допустим. Если поле должно содержать только Base64, неожиданный остаток нельзя молча отбросить.

Затем начинается проверка внутреннего format: действительно ли это нужное изображение, запись или сообщение и подходит ли его размер. Base64 подтверждает только преобразование представления. В примере decoder возвращает `Man`; для реальной картинки после него нужен её parser, разборщик структуры формата.

<a id="reading-connection-patterns-parsing"></a>

[Whole-input validation](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru#reading-content), проверка всего input, не останавливается на допустимом начале: остаток тоже относится к проверяемому полю.

<a id="reading-example-base64-decode"></a>

### Восстановить исходные байты и узнать их количество

`textBytes` содержит четыре знака `TWFu`; `output` вмещает три bytes. Пустой `ignore` не разрешает пропускать дополнительные characters.

```lmx
textBytes :[]char "TWFu"
output :[3]uchar
decoded :size_t 0
endOut :@char
crypto.libsodium\base642bin(@output[0] 3 @textBytes[0] 4 "" @decoded @endOut 1)
```

Проверяются результат, `decoded` и `endOut`, место окончания чтения. Ожидаются три bytes `Man` и полностью потреблённый input.

<a id="reading-figure-6"></a>

![Проверяются data и граница input](images/base64-6.ru.svg)

Числа относятся к конкретному примеру TWFu; при другом input их получают из результатов API.

<a id="reading-navigation-bottom"></a>

**К разделам занимательного чтения:** [Сети и защищённая связь / Сетевой обмен](../read.html?doc=html/reading/index.ru.md&lang=ru#reading-networks-transport) · [Как HTTP clients и servers обмениваются requests и responses](../read.html?doc=html/reading/http.ru.md&lang=ru#reading-connection-base64) · [Как encryption и authentication защищают сообщение](../read.html?doc=html/reading/encryption.ru.md&lang=ru#reading-connection-base64) · [Как serialization упаковывает записи в binary messages](../read.html?doc=html/reading/binary-messages.ru.md&lang=ru#reading-connection-base64) · [Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru#reading-connection-base64) · [Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru#reading-connection-base64)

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

1. Base64 — перевод [канал связи, поддерживающий только текст…](https://en.wikipedia.org/wiki/Base64#:~:text=Base64%20is%20a%20binary-to-text%20encoding).

<a id="reading-source-2"></a>

2. Base64 — перевод [Кодирование Base64 увеличивает размер на 33 процента…](https://en.wikipedia.org/wiki/Base64#:~:text=When%20comparing%20the%20original%20data%20to%20the%20resulting%20encoded%20data).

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
